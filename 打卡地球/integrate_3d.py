# -*- coding: utf-8 -*-
"""Replace index.html's canvas globe with the Three.js GLB earth, keep everything else."""
import base64, os, re, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
idx = os.path.join(BASE, "index.html")
viewer = os.path.join(BASE, "earth-model", "viewer.html")
bak = os.path.join(BASE, "index.before3d.html")
if not os.path.exists(bak):
    shutil.copyfile(idx, bak)

s = open(idx, encoding="utf-8").read()
v = open(viewer, encoding="utf-8").read()
b64 = re.search(r'const GLB_B64 = "([A-Za-z0-9+/=]+)";', v).group(1)

def rep(old, new, label):
    global s
    assert old in s, "NOT FOUND: " + label
    s = s.replace(old, new, 1)

# 1) CSS: three stacked layers
rep(
"#sky{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:none;cursor:grab}\n#sky.dragging{cursor:grabbing}",
"#skyBg,#globe3d,#sky{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:none}\n"
"#skyBg{z-index:0;pointer-events:none}\n"
"#globe3d{z-index:1;pointer-events:none}\n"
"#sky{z-index:2;cursor:grab}\n"
"#sky.dragging{cursor:grabbing}",
"canvas CSS")

# 2) HTML: add two canvases under the interaction canvas
rep("<canvas id=\"sky\"></canvas>",
    "<canvas id=\"skyBg\"></canvas>\n<canvas id=\"globe3d\"></canvas>\n<canvas id=\"sky\"></canvas>",
    "canvas nodes")

# 3) local Three.js libs
rep("<script src=\"products.js\"></script>",
    "<script src=\"products.js\"></script>\n"
    "<script src=\"earth-model/vendor/three.min.js\"></script>\n"
    "<script src=\"earth-model/vendor/GLTFLoader.js\"></script>",
    "script tags")

# 4) contexts
rep("const cv = document.getElementById('sky');\nconst ctx = cv.getContext('2d');",
    "const cv = document.getElementById('sky');\nconst ctx = cv.getContext('2d');\n"
    "const skyBg = document.getElementById('skyBg');\nconst skyCtx = skyBg.getContext('2d');",
    "canvas contexts")

# 5) resize: size background canvas + WebGL renderer
rep("  ctx.setTransform(DPR,0,0,DPR,0,0);\n  cx = W/2; cy = H/2;",
    "  ctx.setTransform(DPR,0,0,DPR,0,0);\n"
    "  skyBg.width = W * DPR; skyBg.height = H * DPR;\n"
    "  skyBg.style.width = W+'px'; skyBg.style.height = H+'px';\n"
    "  skyCtx.setTransform(DPR,0,0,DPR,0,0);\n"
    "  if(renderer3d) renderer3d.setSize(W,H,false);\n"
    "  cx = W/2; cy = H/2;",
    "resize")

# 6) sky drawn on background canvas (local ctx shadows global)
rep("function drawSky(t){\n  // 深空底色",
    "function drawSky(t){\n  const ctx = skyCtx;\n  // 深空底色",
    "drawSky context")

# 7) globe body -> aura only, drawn on background canvas beneath WebGL globe
aura = '''function drawGlobeBody(t){
  const ctx = skyCtx;
  const night=texMode==='night';
  const aura=ctx.createRadialGradient(cx,cy,R*.82,cx,cy,R*1.55);
  if(night){
    aura.addColorStop(0,'rgba(30,120,235,.46)');
    aura.addColorStop(.18,'rgba(20,105,225,.28)');
    aura.addColorStop(.42,'rgba(15,80,200,.12)');
    aura.addColorStop(.72,'rgba(10,55,150,.04)');
    aura.addColorStop(1,'rgba(8,40,120,0)');
  }else{
    aura.addColorStop(0,'rgba(80,190,255,.22)');
    aura.addColorStop(.30,'rgba(50,150,240,.10)');
    aura.addColorStop(.62,'rgba(40,110,220,.05)');
    aura.addColorStop(1,'rgba(20,70,180,0)');
  }
  ctx.fillStyle=aura; ctx.beginPath(); ctx.arc(cx,cy,R*1.55,0,6.2832); ctx.fill();
}

'''
start = s.index("function drawGlobeBody(t){")
end = s.index("function strokePath", start)
s = s[:start] + aura + s[end:]

# 8) Three.js renderer + GLB loader, inserted before animation loop
three = '''/* ---- Three.js GLB earth: renders beneath 2D markers ---- */
const GLB_B64 = "__GLB_BASE64__";
let renderer3d = null, scene3d = null, cam3d = null;
let earthRoot = null, earthMesh = null, earthTex3d = null;

function b64ToBuffer(b64){
  const bin=atob(b64), bytes=new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++) bytes[i]=bin.charCodeAt(i);
  return bytes.buffer;
}
function init3D(){
  try{
    renderer3d = new THREE.WebGLRenderer({canvas:document.getElementById('globe3d'),antialias:true,alpha:true});
    renderer3d.setPixelRatio(Math.min(window.devicePixelRatio||1,2));
    renderer3d.setSize(W,H,false);
    renderer3d.setClearColor(0x000000,0);
    renderer3d.outputEncoding = THREE.sRGBEncoding;
    scene3d = new THREE.Scene();
    cam3d = new THREE.OrthographicCamera(-1,1,1,-1,0.1,100);
    cam3d.position.set(0,0,10); cam3d.lookAt(0,0,0);
    scene3d.add(new THREE.AmbientLight(0xffffff,1.35));
    const key=new THREE.DirectionalLight(0xffffff,1.65);
    key.position.set(-3,2.2,4); scene3d.add(key);
    const fill=new THREE.DirectionalLight(0x6fb4ff,.50);
    fill.position.set(3,-1,-2); scene3d.add(fill);
    new THREE.GLTFLoader().parse(b64ToBuffer(GLB_B64),'',gltf=>{
      earthRoot=gltf.scene;
      earthRoot.rotation.order='XYZ';
      scene3d.add(earthRoot);
      earthRoot.traverse(o=>{ if(o.isMesh && o.material && o.material.map) earthMesh=o; });
    },err=>{ console.error('GLB load failed',err); });
  }catch(e){ console.error('WebGL init failed',e); }
}
/* orthographic camera frustum matches project(): sphere radius 1 -> R pixels,
   sphere centre at (cx,cy). Euler XYZ(pitch,yaw,0) equals Rx(pitch)*Ry(yaw),
   the exact rotation used by project(). */
function sync3D(){
  if(!renderer3d||!cam3d||!scene3d) return;
  cam3d.left=-cx/R; cam3d.right=(W-cx)/R;
  cam3d.top=cy/R;   cam3d.bottom=(cy-H)/R;
  cam3d.updateProjectionMatrix();
  if(earthRoot) earthRoot.rotation.set(pitch,yaw,0);
  renderer3d.render(scene3d,cam3d);
}

'''
rep("/* ---- animation loop ---- */", three + "/* ---- animation loop ---- */", "three init")

# 9) render: draw 3D globe after 2D layers
rep("  // 写实贴图模式下不再绘制线框经纬网与大陆轮廓(纹理已含真实地形)\n  drawMarkers(t);\n  drawActiveRoute(t);\n}",
    "  drawMarkers(t);\n  drawActiveRoute(t);\n  sync3D();\n}",
    "render")

# 10) texture switch now swaps GLB material texture
old_tex = s[s.index("function loadGlobeTexture(mode){"):s.index("function invalidateGlobe()")]
new_tex = '''function loadGlobeTexture(mode){
  const img = new Image();
  img.onload = ()=>{
    texMode=mode; globeReady=true;
    if(earthMesh){
      if(!earthTex3d) earthTex3d=new THREE.Texture(img);
      else earthTex3d.image=img;
      earthTex3d.flipY=false;              // glTF UV convention
      earthTex3d.encoding=THREE.sRGBEncoding;
      earthTex3d.needsUpdate=true;
      earthMesh.material.map=earthTex3d;
      earthMesh.material.needsUpdate=true;
    }
  };
  img.src = mode==='night' ? 'earth-ref.jpg' : 'earth-day.jpg';
}
'''
s = s.replace(old_tex, new_tex, 1)

# 11) boot: start 3D
rep("loadGlobeTexture('night');   // 默认: 抖音同款(亮青绿海洋+城市灯光)",
    "init3D();\nloadGlobeTexture('night');   // 默认: 抖音同款(亮青绿海洋+城市灯光)",
    "boot init3D")

s = s.replace("__GLB_BASE64__", b64)
open(idx, "w", encoding="utf-8").write(s)
print("integrated index.html:", os.path.getsize(idx), "bytes")
print("backup kept at:", bak)

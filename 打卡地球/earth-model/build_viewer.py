# -*- coding: utf-8 -*-
"""Build a single-file, draggable 3D earth viewer with the GLB embedded as base64."""
import base64, os

BASE = os.path.dirname(os.path.abspath(__file__))
glb = open(os.path.join(BASE, "earth.glb"), "rb").read()
b64 = base64.b64encode(glb).decode("ascii")

HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>EARTH · 3D 模型查看器</title>
<style>
  :root{
    --cyan:#5ce1ff; --txt:#e8f4ff; --dim:#7d97b5;
    --mono:"SFMono-Regular",Consolas,"Liberation Mono",monospace;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{height:100%;overflow:hidden;background:#02060f;color:var(--txt);
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei",sans-serif}
  #stage{position:absolute;inset:0}
  canvas{display:block;touch-action:none}

  .brand{position:absolute;z-index:5;left:34px;top:30px;pointer-events:none}
  .brand .kicker{font:10px var(--mono);letter-spacing:.34em;color:var(--cyan);opacity:.85}
  .brand h1{font-size:20px;font-weight:600;letter-spacing:.16em;margin-top:9px}
  .brand .rule{width:42px;height:1px;background:linear-gradient(90deg,var(--cyan),transparent);margin-top:12px}
  .brand .sub{font:10px/1.7 var(--mono);color:var(--dim);letter-spacing:.18em;margin-top:9px}

  .hud{position:absolute;z-index:5;right:30px;top:30px;display:flex;flex-direction:column;
    align-items:flex-end;gap:10px}
  .btn{border:1px solid rgba(92,225,255,.28);background:rgba(10,24,42,.55);color:var(--dim);
    font:11px var(--mono);letter-spacing:.1em;padding:9px 15px;border-radius:6px;cursor:pointer;
    backdrop-filter:blur(10px);transition:.2s}
  .btn:hover{border-color:var(--cyan);color:var(--cyan)}
  .btn.on{border-color:var(--cyan);color:var(--cyan);background:rgba(92,225,255,.10)}

  .meta{position:absolute;z-index:5;left:34px;bottom:28px;pointer-events:none;
    font:10px/1.9 var(--mono);letter-spacing:.14em;color:var(--dim)}
  .meta b{color:var(--cyan);font-weight:500}
  .hint{position:absolute;z-index:5;right:30px;bottom:28px;pointer-events:none;
    font:10px var(--mono);letter-spacing:.12em;color:var(--dim)}
  .hint span{color:var(--cyan)}

  .loading{position:absolute;inset:0;z-index:9;display:flex;align-items:center;justify-content:center;
    background:#02060f;transition:opacity .6s;font:11px var(--mono);letter-spacing:.3em;color:var(--cyan)}
  .loading.done{opacity:0;pointer-events:none}
  .loading .dot{display:inline-block;width:5px;height:5px;border-radius:50%;background:var(--cyan);
    margin-left:12px;animation:pulse 1s infinite alternate}
  @keyframes pulse{from{opacity:.2;transform:scale(.7)}to{opacity:1;transform:scale(1.25)}}

  @media (max-width:640px){
    .brand{left:18px;top:20px}.brand h1{font-size:16px}
    .hud{right:18px;top:20px}.meta{left:18px;bottom:20px}.hint{right:18px;bottom:20px;font-size:9px}
  }
</style>
</head>
<body>
<div id="stage"></div>

<div class="brand">
  <div class="kicker">3D MODEL / GLB</div>
  <h1>EARTH</h1>
  <div class="rule"></div>
  <div class="sub">TEXTURED GLOBE · 25,600 TRIANGLES</div>
</div>

<div class="hud">
  <button class="btn on" id="spinBtn">◉ 自动旋转</button>
  <button class="btn" id="resetBtn">↺ 重置视角</button>
</div>

<div class="meta">
  <div>MODEL <b>earth.glb</b></div>
  <div>TEXTURE <b>earth-ref.jpg</b></div>
</div>
<div class="hint"><span>拖动</span> 旋转　<span>滚轮 / 双指</span> 缩放</div>

<div class="loading" id="loading">LOADING MODEL<span class="dot"></span></div>

<script src="vendor/three.min.js"></script>
<script src="vendor/OrbitControls.js"></script>
<script src="vendor/GLTFLoader.js"></script>
<script>
const GLB_B64 = "__GLB_BASE64__";

const stage = document.getElementById('stage');
const scene = new THREE.Scene();
scene.fog = null;

const camera = new THREE.PerspectiveCamera(42, innerWidth/innerHeight, 0.1, 200);
camera.position.set(0, 0.65, 3.35);

const renderer = new THREE.WebGLRenderer({antialias:true, alpha:false});
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
renderer.setClearColor(0x02060f, 1);
renderer.outputEncoding = THREE.sRGBEncoding;
stage.appendChild(renderer.domElement);

// --- starfield ---
const starGeo = new THREE.BufferGeometry();
const N = 1400, sp = new Float32Array(N*3);
let seed = 20261206;
function rnd(){ seed=(seed*1103515245+12345)&0x7fffffff; return seed/0x7fffffff; }
for(let i=0;i<N;i++){
  const u=rnd()*2-1, th=rnd()*Math.PI*2, r=28+rnd()*42;
  const s=Math.sqrt(1-u*u);
  sp[i*3]=r*s*Math.cos(th); sp[i*3+1]=r*u; sp[i*3+2]=r*s*Math.sin(th);
}
starGeo.setAttribute('position', new THREE.BufferAttribute(sp,3));
const stars = new THREE.Points(starGeo, new THREE.PointsMaterial({
  color:0xa8ccff, size:0.14, sizeAttenuation:true, transparent:true, opacity:.82,
  depthWrite:false
}));
scene.add(stars);

// --- lighting for PBR material ---
scene.add(new THREE.AmbientLight(0xffffff, 1.25));
const key = new THREE.DirectionalLight(0xffffff, 1.75);
key.position.set(-3, 2.2, 4);
scene.add(key);
const fill = new THREE.DirectionalLight(0x6fb4ff, .55);
fill.position.set(3, -1, -2);
scene.add(fill);

const controls = new THREE.OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = .06;
controls.enablePan = false;
controls.minDistance = 1.55;
controls.maxDistance = 7;
controls.rotateSpeed = .62;
controls.zoomSpeed = .85;
controls.autoRotate = true;
controls.autoRotateSpeed = .55;

const spinBtn = document.getElementById('spinBtn');
const resetBtn = document.getElementById('resetBtn');
spinBtn.onclick = ()=>{
  controls.autoRotate = !controls.autoRotate;
  spinBtn.classList.toggle('on', controls.autoRotate);
};
resetBtn.onclick = ()=>{
  camera.position.set(0, .65, 3.35);
  controls.target.set(0,0,0);
  if(earthRoot) earthRoot.rotation.set(0, -108*Math.PI/180, 0);
  controls.update();
};
controls.addEventListener('start', ()=>{
  if(controls.autoRotate){ controls.autoRotate=false; spinBtn.classList.remove('on'); }
});

let earthRoot = null;
function decodeB64(b64){
  const bin = atob(b64), bytes = new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++) bytes[i]=bin.charCodeAt(i);
  return bytes.buffer;
}
const loader = new THREE.GLTFLoader();
loader.parse(decodeB64(GLB_B64), '', gltf=>{
  earthRoot = gltf.scene;
  earthRoot.rotation.y = -108*Math.PI/180;  // face China toward camera
  scene.add(earthRoot);
  document.getElementById('loading').classList.add('done');
}, err=>{
  document.getElementById('loading').textContent = 'MODEL LOAD FAILED: ' + err;
  console.error(err);
});

addEventListener('resize', ()=>{
  camera.aspect = innerWidth/innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

function animate(){
  requestAnimationFrame(animate);
  stars.rotation.y += .00008;
  controls.update();
  renderer.render(scene, camera);
}
animate();
</script>
</body>
</html>
'''

out = os.path.join(BASE, "viewer.html")
open(out, "w", encoding="utf-8").write(HTML.replace("__GLB_BASE64__", b64))
print("viewer.html written:", os.path.getsize(out), "bytes")

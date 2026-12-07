/* ============================================================
   我的打卡地球 — 数据文件（支持 市 / 县区 / 镇乡 三级）
   改这里就能换成你自己的足迹，主程序一行都不用动。

   字段说明：
   level:  "city" 市级 | "county" 县/区 | "town" 镇/乡/街道
   parent: 上级地点名称（市级留空）
   type:   "done" 已去过（青色） | "want" 心愿单（洋红）
   ============================================================ */

const PROFILE = {
  title: "我的足迹地图",
  subtitle: "EVERY PLACE, A STORY",
  goal: 100,
  home: "长沙"
};

const PLACES = [
  /* ───────── 市级 ───────── */
  { name: "长沙",   region: "湖南",     level:"city", parent:"", lat: 28.2282, lng: 112.9388, type: "done", date: "Home",     note: "起点。橘子洲的晚风，和永远排队的小吃街。" },
  { name: "北京",   region: "华北",     level:"city", parent:"", lat: 39.9042, lng: 116.4074, type: "done", date: "2025.05",  note: "故宫的红墙和胡同里的自行车铃。" },
  { name: "上海",   region: "华东",     level:"city", parent:"", lat: 31.2304, lng: 121.4737, type: "done", date: "2025.10",  note: "外滩的灯亮起来那一刻，黄浦江把两边分开。" },
  { name: "广州",   region: "华南",     level:"city", parent:"", lat: 23.1291, lng: 113.2644, type: "done", date: "2024.08",  note: "早茶的蒸汽，和骑楼下躲过的那场雨。" },
  { name: "深圳",   region: "华南",     level:"city", parent:"", lat: 22.5431, lng: 114.0579, type: "done", date: "2024.08",  note: "从深圳湾望出去，对面是另一座城。" },
  { name: "成都",   region: "西南",     level:"city", parent:"", lat: 30.5728, lng: 104.0668, type: "done", date: "2025.02",  note: "熊猫基地的清晨，和火锅沸腾的半夜。" },
  { name: "重庆",   region: "西南",     level:"city", parent:"", lat: 29.5630, lng: 106.5516, type: "done", date: "2025.02",  note: "轻轨穿过楼房，山城的立体让人迷路也很快乐。" },
  { name: "西安",   region: "西北",     level:"city", parent:"", lat: 34.3416, lng: 108.9398, type: "done", date: "2024.10",  note: "城墙上的日落，兵马俑坑里安静的两千年。" },
  { name: "杭州",   region: "华东",     level:"city", parent:"", lat: 30.2741, lng: 120.1551, type: "done", date: "2026.04",  note: "西湖的雨，龙井的茶，断桥没有雪但有人。" },
  { name: "厦门",   region: "华东",     level:"city", parent:"", lat: 24.4798, lng: 118.0894, type: "done", date: "2023.07",  note: "鼓浪屿的琴声和海，橘子汽水味的夏天。" },
  { name: "昆明",   region: "西南",     level:"city", parent:"", lat: 25.0389, lng: 102.7183, type: "done", date: "2026.01",  note: "四季如春是真的，滇池的海鸥也是。" },
  { name: "哈尔滨", region: "东北",     level:"city", parent:"", lat: 45.8038, lng: 126.5350, type: "done", date: "2025.01",  note: "零下二十度，冰雪大世界亮起来像另一个星球。" },

  /* ───────── 长沙 → 县/区 ───────── */
  { name: "长沙县", region: "湖南·长沙", level:"county", parent:"长沙", lat:28.2482, lng:113.0816, type:"done", date:"2025.06", note:"星沙的夜市，和榨菜飘香的田间路。" },
  { name: "宁乡市", region: "湖南·长沙", level:"county", parent:"长沙", lat:28.2881, lng:112.5639, type:"done", date:"2025.09", note:"花明楼与灰汤温泉，密印寺的钟声。" },
  { name: "浏阳市", region: "湖南·长沙", level:"county", parent:"长沙", lat:28.1637, lng:113.6376, type:"want", date:"",         note:"烟花之乡，想看一次周末的焰火晚会。" },
  { name: "望城区", region: "湖南·长沙", level:"county", parent:"长沙", lat:28.7014, lng:112.8811, type:"done", date:"2026.03", note:"湘江边的古镇，铜官窑的釉色。" },

  /* ───────── 长沙 → 镇/乡（parent 可指向县）───────── */
  { name: "靖港镇",   region:"湖南·长沙·望城", level:"town", parent:"望城区", lat:28.8706, lng:112.8878, type:"done", date:"2026.03", note:"古镇的老街，香干和糖油粑粑。" },
  { name: "铜官镇",   region:"湖南·长沙·望城", level:"town", parent:"望城区", lat:28.7571, lng:112.8884, type:"want", date:"",         note:"唐代彩瓷遗址，想亲手拉一次坯。" },
  { name: "花明楼镇", region:"湖南·长沙·宁乡", level:"town", parent:"宁乡市", lat:28.0194, lng:112.7581, type:"done", date:"2025.09", note:"故居前的荷花塘，游客不多很安静。" },

  /* ───────── 杭州 → 县/区 → 镇 ───────── */
  { name: "西湖区",  region:"浙江·杭州", level:"county", parent:"杭州", lat:30.2424, lng:120.1337, type:"done", date:"2026.04", note:"龙井村与九溪，茶香藏在山坞里。" },
  { name: "桐庐县",  region:"浙江·杭州", level:"county", parent:"杭州", lat:29.7839, lng:119.6972, type:"done", date:"2026.04", note:"富春江畔，黄公望笔下的山水。" },
  { name: "嘉兴",    region:"浙江",       level:"city",  parent:"",   lat:30.7461, lng:120.7555, type:"want", date:"", note:"南湖的红船，和月河历史街区的灯火。" },
  { name: "乌镇",    region:"浙江·嘉兴", level:"town", parent:"嘉兴", lat:30.7448, lng:120.4985, type:"want", date:"", note:"水乡的夜，摇橹船穿过石桥。" },

  /* ───────── 成都 → 县/区 → 镇 ───────── */
  { name: "都江堰市", region:"四川·成都", level:"county", parent:"成都", lat:31.0023, lng:103.6204, type:"done", date:"2025.02", note:"鱼嘴分水，两千年前的水利智慧。" },
  { name: "青城山镇", region:"四川·成都·都江堰", level:"town", parent:"都江堰市", lat:30.9018, lng:103.5568, type:"done", date:"2025.02", note:"青城山下的道家烟火，白果炖鸡。" },
  { name: "彭州市",   region:"四川·成都", level:"county", parent:"成都", lat:30.9878, lng:103.9399, type:"want", date:"", note:"牡丹与雪山同框的地方。" },

  /* ───────── 北京 → 区 → 镇 ───────── */
  { name: "密云区",   region:"北京", level:"county", parent:"北京", lat:40.3785, lng:116.8399, type:"done", date:"2025.05", note:"水库边的鱼街，空气好得像另一个地方。" },
  { name: "古北口镇", region:"北京·密云", level:"town", parent:"密云区", lat:40.6872, lng:117.1668, type:"want", date:"", note:"长城脚下的古镇，司马台夜游。" },

  /* ───────── 心愿城市 ───────── */
  { name: "东京",   region: "日本",     level:"city", parent:"", lat: 35.6762, lng: 139.6503, type: "want", date: "", note: "想看一次樱花落的速度。" },
  { name: "巴黎",   region: "法国",     level:"city", parent:"", lat: 48.8566, lng: 2.3522,   type: "want", date: "", note: "塞纳河畔，随便坐下来喝一杯咖啡。" },
  { name: "冰岛",   region: "北欧",     level:"city", parent:"", lat: 64.1466, lng: -21.9426, type: "want", date: "", note: "极光、冰川、黑沙滩，地球的原始界面。" },
  { name: "纽约",   region: "美国",     level:"city", parent:"", lat: 40.7128, lng: -74.0060, type: "want", date: "", note: "在时代广场抬头，看那些巨大的屏幕。" },
  { name: "开普敦", region: "南非",     level:"city", parent:"", lat: -33.9249, lng: 18.4241, type: "want", date: "", note: "好望角的风，和桌山上的云。" },
  { name: "悉尼",   region: "澳大利亚", level:"city", parent:"", lat: -33.8688, lng: 151.2093, type: "want", date: "", note: "歌剧院的白帆，和南半球不同的星空。" }
];

/* 旧数据兼容：没有 level 字段的按市级处理 */
(function(){ PLACES.forEach(p=>{ if(!p.level) p.level='city'; if(p.parent===undefined) p.parent=''; }); })();

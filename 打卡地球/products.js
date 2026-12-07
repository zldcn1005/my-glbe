/* ============================================================
   我的打卡地球 — 当地特色产物 / 回购清单

   每条产物通过 place 关联 data.js 里的地点名，
   打开该地点的「特产回购」标签就能看到。

   contact 填卖家联系方式（微信 / 电话 / 店铺名均可），
   界面上一键复制，方便回购。预置的联系方式是示例占位，
   请换成你自己的真实卖家信息。

   cat 可选：吃的 / 手作 / 伴手礼 / 其他
   bought: true = 已经回购过
   ============================================================ */

const PRODUCTS = [
  {
    id: "p101", place: "长沙", name: "茶颜悦色·幽兰拿铁", cat: "吃的",
    desc: "现打的奶油顶撒碧根果碎，茶底是栀子香。只有长沙有，离开就喝不到这个味。",
    price: "约 ¥18 / 杯", seller: "黄兴路步行街店",
    contact: "示例：小程序搜「茶颜悦色」", bought: false,
    note: "回家想喝就找代购，记得选「幽兰」不要换茶底。"
  },
  {
    id: "p102", place: "长沙", name: "臭豆腐真空装", cat: "伴手礼",
    desc: "黑色经典那家的真空包，回家空气炸锅五分钟就能复原八成。",
    price: "约 ¥35 / 盒", seller: "坡子街黑色经典",
    contact: "示例：微信 demo_cs_stinky（请替换）", bought: true,
    note: "已回购一次，解冻别用微波炉，会软。"
  },
  {
    id: "p201", place: "成都", name: "郫县豆瓣（三年陈）", cat: "吃的",
    desc: "炒菜的灵魂。三年陈的酱香更厚，火锅底料也靠它撑着。",
    price: "约 ¥28 / 瓶", seller: "郫都区老作坊",
    contact: "示例：淘宝搜「丹丹豆瓣 三年陈」", bought: false,
    note: "玻璃瓶别托运，上次碎了一行李箱。"
  },
  {
    id: "p202", place: "成都", name: "熊猫基地竹编摆件", cat: "手作",
    desc: "景区门口老师傅现编的小熊猫，竹篾细得像头发丝。",
    price: "约 ¥60 / 个", seller: "熊猫基地门口摊位",
    contact: "示例：微信 demo_panda_bamboo（请替换）", bought: false,
    note: "可以让他刻名字，加十块。"
  },
  {
    id: "p301", place: "杭州", name: "明前龙井（狮峰）", cat: "吃的",
    desc: "清明前采的头茬，豆香明显，泡完叶子还立着。",
    price: "约 ¥280 / 50g", seller: "龙井村茶农",
    contact: "示例：微信 demo_longjing_tea（请替换）", bought: false,
    note: "认准狮峰产区，买前先要一小样试喝。"
  },
  {
    id: "p302", place: "杭州", name: "西湖藕粉", cat: "伴手礼",
    desc: "冲出来是透明的稠糊，撒桂花干，冬天早上喝一碗很舒服。",
    price: "约 ¥45 / 盒", seller: "河坊街老字号",
    contact: "示例：淘宝搜「西湖藕粉 桂花」", bought: true,
    note: "已回购，记得买小袋装更好冲。"
  },
  {
    id: "p401", place: "厦门", name: "鼓浪屿馅饼", cat: "吃的",
    desc: "绿豆馅的最经典，酥皮掉渣，配铁观音刚好。",
    price: "约 ¥38 / 盒", seller: "龙头路老字号",
    contact: "示例：微信 demo_gulangyu（请替换）", bought: false,
    note: "保质期短，别买太多。"
  },
  {
    id: "p501", place: "北京", name: "稻香村点心匣子", cat: "伴手礼",
    desc: "自行挑样装一盒，山楂锅盔和拿破仑永远先抢空。",
    price: "约 ¥120 / 盒", seller: "前门大栅栏店",
    contact: "示例：小程序搜「稻香村」", bought: false,
    note: "认准三禾标志，别买成山寨的。"
  },
  {
    id: "p601", place: "西安", name: "陕西皮影小摆件", cat: "手作",
    desc: "牛皮刻的，透光看纹路特别细。小尺寸适合带回家。",
    price: "约 ¥80 / 件", seller: "回民街手艺铺",
    contact: "示例：微信 demo_pixi_xi（请替换）", bought: false,
    note: "买带框的，裸片容易折。"
  }
];

# -*- coding: utf-8 -*-
"""站点模板：页头/页脚/组件/CSS/JS。"""
import json

SITE = "https://freq.kjpwr.com"
BRAND = "科嘉电气"
BRAND_EN = "KJ Electric"
COMPANY = "山东科嘉电气有限公司"
PHONE = "15820090586"
PHONE_SHOW = "158-2009-0586"
EMAIL = "15820090586@163.com"
ADDR = "济南市章丘区世纪大道1617号"
WECHAT = "15820090586"
WHATSAPP = "+8615820090586"
SLOGAN = "变频变压电源 · 频率转换专家"
SLOGAN_EN = "Frequency Conversion Power Supply Expert"

NAV = [
    ("首页", "/", []),
    ("产品中心", "/products/", [
        ("50Hz 转 60Hz 变频电源", "/products/50hz-to-60hz.html"),
        ("60Hz 转 50Hz 变频电源", "/products/60hz-to-50hz.html"),
        ("50/60Hz 双频可切换电源", "/products/50-60hz-dual.html"),
        ("400Hz 中频航空电源", "/products/400hz.html"),
        ("100–2000Hz 宽频电源", "/products/100-2000hz.html"),
        ("稳频稳压电源 CVCF", "/products/cvcf.html"),
    ]),
    ("应用方案", "/applications/", [
        ("出口设备出厂测试供电", "/applications/export-testing.html"),
        ("进口设备国内电网供电", "/applications/import-equipment.html"),
        ("航空地面保障电源", "/applications/aviation-400hz.html"),
        ("船舶与岸电供电", "/applications/marine-shore-power.html"),
        ("中频感应加热与超声", "/applications/induction-heating.html"),
    ]),
    ("频率知识库", "/frequency/", [
        ("50Hz 与 60Hz 的区别", "/frequency/50hz-vs-60hz.html"),
        ("60Hz 设备接 50Hz 电网", "/frequency/60hz-equipment-on-50hz.html"),
        ("400Hz 电源原理与应用", "/frequency/400hz-basics.html"),
        ("变频器与变频电源的区别", "/frequency/vfd-vs-vfp.html"),
    ]),
    ("选型与下载", "/selection.html", []),
    ("关于科嘉", "/about.html", []),
    ("新闻动态", "/news/", []),
    ("联系我们", "/contact.html", []),
]

NAV_EN = [
    ("Home", "/en/", []),
    ("Products", "/en/products/", [
        ("50Hz to 60Hz Power Supply", "/en/products/50hz-to-60hz-power-supply.html"),
        ("60Hz to 50Hz Power Supply", "/en/products/60hz-to-50hz-power-supply.html"),
        ("400Hz Ground Power Unit", "/en/products/400hz-ground-power-unit.html"),
    ]),
    ("Applications", "/en/#applications", []),
    ("About", "/en/about.html", []),
    ("Contact", "/en/contact.html", []),
]

FLOAT_SVG = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7A2 2 0 0 1 22 16.9z"/></svg>',
    "wechat": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M9.3 4C5.2 4 2 6.7 2 10c0 1.9 1.1 3.6 2.8 4.7L4 17l2.6-1.4c.8.2 1.7.4 2.7.4h.6a5.5 5.5 0 0 1-.2-1.5c0-3.2 3.1-5.7 7-5.7h.6C16.6 6.1 13.3 4 9.3 4zm-2.4 3.4c.6 0 1 .5 1 1s-.4 1-1 1-1-.5-1-1 .4-1 1-1zm4.8 0c.6 0 1 .5 1 1s-.4 1-1 1-1-.5-1-1 .4-1 1-1z"/><path d="M22 14c0-2.6-2.6-4.7-5.8-4.7s-5.8 2.1-5.8 4.7 2.6 4.7 5.8 4.7c.7 0 1.4-.1 2-.3l2.2 1.2-.5-1.9c1.3-.9 2.1-2.2 2.1-3.7zm-7.7-1.6c.5 0 .9.4.9.9s-.4.9-.9.9-.9-.4-.9-.9.4-.9.9-.9zm3.9 0c.5 0 .9.4.9.9s-.4.9-.9.9-.9-.4-.9-.9.4-.9.9-.9z"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.5 15.2L2 22l4.9-1.4A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.2 1.2-1.7 1.2-.5.1-1 .1-1.7-.1a11 11 0 0 1-5.5-4.8c-.4-.7-.7-1.5-.7-2.2 0-.8.4-1.3.7-1.6.2-.2.4-.3.6-.3h.5c.2 0 .4 0 .5.4l.7 1.6c.1.2 0 .4-.1.5l-.4.5c-.1.2-.2.3-.1.5.3.6 1.5 2 2.6 2.5.2.1.4.1.5-.1l.6-.7c.1-.2.3-.2.5-.1l1.6.8c.2.1.3.2.3.4 0 .1 0 .6-.1.9z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 6 10 7 10-7"/></svg>',
    "top": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 14 6-6 6 6"/></svg>',
}

CSS = r"""
:root{
  --navy:#0a2a52; --navy-2:#0f3c73; --blue:#1668b3; --cyan:#17a2ad;
  --accent:#f0a33c; --ink:#17202b; --muted:#5e6c7e; --line:#e2e9f1;
  --bg:#f5f8fc; --white:#fff; --radius:14px; --shadow:0 12px 30px rgba(10,42,82,.08);
  --shadow-lg:0 22px 50px rgba(10,42,82,.14); --max:1240px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:"PingFang SC","Microsoft YaHei","Hiragino Sans GB",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;
  color:var(--ink);background:var(--white);font-size:16px;line-height:1.8;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:inherit;text-decoration:none}
h1,h2,h3,h4{line-height:1.35;margin:0;color:var(--navy);font-weight:700}
p{margin:0 0 14px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 24px}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:13px;letter-spacing:.14em;color:var(--cyan);font-weight:600;text-transform:uppercase}
.eyebrow::before{content:"";width:26px;height:2px;background:var(--cyan);display:block}
.sec{padding:78px 0}
.sec.alt{background:var(--bg)}
.sec-head{max-width:760px;margin:0 auto 46px;text-align:center}
.sec-head h2{font-size:34px;margin:14px 0 12px}
.sec-head p{color:var(--muted);margin:0}
.btn{display:inline-flex;align-items:center;gap:9px;padding:13px 26px;border-radius:999px;font-weight:600;font-size:15px;
  border:1px solid transparent;cursor:pointer;transition:.25s}
.btn-primary{background:linear-gradient(135deg,var(--blue),var(--cyan));color:#fff;box-shadow:0 12px 24px rgba(22,104,179,.26)}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 16px 30px rgba(22,104,179,.34)}
.btn-ghost{border-color:rgba(255,255,255,.6);color:#fff}
.btn-ghost:hover{background:rgba(255,255,255,.14)}
.btn-line{border-color:var(--line);color:var(--navy);background:#fff}
.btn-line:hover{border-color:var(--blue);color:var(--blue)}

/* 顶部信息条 */
.topbar{background:var(--navy);color:#c8daef;font-size:13px}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;height:38px;gap:16px}
.topbar a{color:#c8daef}
.topbar .tb-left{display:flex;gap:22px;flex-wrap:wrap}
.topbar .tb-right{display:flex;gap:16px;align-items:center}
.topbar .tb-contact{display:flex;align-items:center;gap:6px}
.topbar svg{width:14px;height:14px}
.lang-switch{border:1px solid rgba(200,218,239,.4);border-radius:999px;padding:3px 12px;font-size:12px}

/* 页头 */
.header{position:sticky;top:0;z-index:60;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.header .wrap{display:flex;align-items:center;justify-content:space-between;height:84px;gap:12px}
.brand{display:flex;align-items:center;gap:14px;flex-shrink:0}
.brand img{height:40px;width:auto}
.brand .bt{display:flex;flex-direction:column;line-height:1.25}
.brand .bt b{font-size:19px;color:var(--navy);letter-spacing:.02em;white-space:nowrap}
.brand .bt span{font-size:11.5px;color:var(--muted);letter-spacing:.04em;white-space:nowrap}
.nav{display:flex;align-items:center;gap:2px}
.nav>li{position:relative;list-style:none}
.nav>li>a{display:block;padding:30px 12px;font-size:15px;font-weight:600;color:#22303f;position:relative;white-space:nowrap}
.nav>li>a::after{content:"";position:absolute;left:12px;right:12px;bottom:20px;height:2px;background:linear-gradient(90deg,var(--blue),var(--cyan));
  transform:scaleX(0);transition:.25s;transform-origin:left}
.nav>li:hover>a::after,.nav>li.active>a::after{transform:scaleX(1)}
.nav>li>a:hover{color:var(--blue)}
.dropdown{position:absolute;top:100%;left:0;min-width:260px;background:#fff;border-radius:12px;box-shadow:var(--shadow-lg);
  padding:10px;opacity:0;visibility:hidden;transform:translateY(8px);transition:.22s;border:1px solid var(--line)}
.nav>li:hover .dropdown{opacity:1;visibility:visible;transform:none}
.dropdown a{display:block;padding:10px 14px;border-radius:8px;font-size:14.5px;color:#33404f}
.dropdown a:hover{background:var(--bg);color:var(--blue)}
.head-cta{display:flex;align-items:center;gap:14px;flex-shrink:0}
.head-phone{display:flex;flex-direction:column;line-height:1.2;text-align:right}
.head-phone small{font-size:12px;color:var(--muted)}
.head-phone b{font-size:19px;color:var(--navy);letter-spacing:.02em}
.burger{display:none;width:44px;height:44px;border:1px solid var(--line);border-radius:10px;background:#fff;align-items:center;justify-content:center}
.burger span{display:block;width:20px;height:2px;background:var(--navy);position:relative}
.burger span::before,.burger span::after{content:"";position:absolute;left:0;width:20px;height:2px;background:var(--navy)}
.burger span::before{top:-6px}.burger span::after{top:6px}

/* 首屏 */
.hero{position:relative;min-height:620px;display:flex;align-items:center;overflow:hidden;background:var(--navy)}
.hero .slides{position:absolute;inset:0}
.hero .slide{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;transition:opacity 1.1s;transform:scale(1.03)}
.hero .slide.on{opacity:1}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(6,26,50,.86) 0%,rgba(8,40,76,.62) 48%,rgba(10,42,82,.22) 100%),linear-gradient(180deg,rgba(6,26,50,.10) 60%,rgba(245,248,252,.06) 100%)}
.hero .wrap{position:relative;z-index:2;padding-top:40px;padding-bottom:60px}
.hero .eyebrow{color:#7fe3e8}
.hero .eyebrow::before{background:#7fe3e8}
.hero h1{font-size:52px;color:#fff;margin:18px 0 18px;letter-spacing:.01em;max-width:840px}
.hero h1 em{font-style:normal;color:#8fe9ee}
.hero .sub{color:#cfe1f3;font-size:18px;max-width:680px;line-height:1.85}
.hero .acts{display:flex;gap:14px;margin-top:32px;flex-wrap:wrap}
.hero .facts{display:flex;gap:40px;margin-top:46px;flex-wrap:wrap;color:#fff}
.hero .facts div{display:flex;flex-direction:column}
.hero .facts b{font-size:30px;letter-spacing:.01em;color:#8fe9ee}
.hero .facts span{font-size:13.5px;color:#bcd2e8}
.hero .dots{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);display:flex;gap:9px;z-index:3}
.hero .dots i{width:9px;height:9px;border-radius:50%;background:rgba(255,255,255,.45);cursor:pointer}
.hero .dots i.on{background:#8fe9ee;width:26px;border-radius:6px}

/* 频率选择条 */
.freq-strip{position:relative;z-index:5;margin-top:-46px}
.freq-strip .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;background:transparent}
.freq-card{background:#fff;border-radius:var(--radius);padding:22px 20px;box-shadow:var(--shadow);border:1px solid var(--line);
  display:flex;gap:16px;align-items:center;transition:.25s}
.freq-card:hover{transform:translateY(-4px);box-shadow:var(--shadow-lg);border-color:#cfe3f6}
.freq-card .hz{width:74px;height:74px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex-direction:column;
  background:linear-gradient(135deg,#eaf3fc,#dff0f5);color:var(--blue);font-weight:800;font-size:19px;flex-shrink:0}
.freq-card .hz.w{white-space:nowrap;font-size:13px;letter-spacing:-.01em;line-height:1.2}
.freq-card .hz small{font-size:11px;font-weight:600;color:var(--muted);letter-spacing:.06em}
.freq-card b{display:block;font-size:16px;color:var(--navy);margin-bottom:2px}
.freq-card span{font-size:13px;color:var(--muted);line-height:1.6}

/* 产品卡 */
.grid{display:grid;gap:24px}
.grid.g3{grid-template-columns:repeat(3,1fr)}
.grid.g2{grid-template-columns:repeat(2,1fr)}
.grid.g4{grid-template-columns:repeat(4,1fr)}
.p-card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;transition:.28s;display:flex;flex-direction:column}
.p-card:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg);border-color:#cfe3f6}
.p-media{aspect-ratio:4/3;background:#fff;display:flex;align-items:center;justify-content:center;border-bottom:1px solid #f0f4f9;padding:8px}
.p-media img{width:100%;height:100%;object-fit:contain}
.p-body{padding:22px 22px 24px;display:flex;flex-direction:column;gap:10px;flex:1}
.p-body h3{font-size:18.5px}
.p-body p{font-size:14px;color:var(--muted);margin:0;line-height:1.75}
.chips{display:flex;flex-wrap:wrap;gap:7px;margin-top:2px}
.chips i{font-style:normal;font-size:12px;padding:3px 10px;border-radius:999px;background:#eef5fc;color:#2b6fae}
.p-more{margin-top:auto;padding-top:14px;font-size:14px;font-weight:600;color:var(--blue);display:flex;align-items:center;gap:6px}
.p-more::after{content:"→";transition:.25s}
.p-card:hover .p-more::after{transform:translateX(4px)}

/* 特色条 */
.feats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}
.feat{background:#fff;padding:30px 26px}
.feat .ic{width:46px;height:46px;border-radius:12px;background:linear-gradient(135deg,#eaf3fc,#ddf1f4);display:flex;align-items:center;justify-content:center;margin-bottom:16px}
.feat .ic svg{width:24px;height:24px;stroke:var(--blue);fill:none;stroke-width:1.7}
.feat b{display:block;font-size:16.5px;color:var(--navy);margin-bottom:8px}
.feat p{font-size:13.5px;color:var(--muted);margin:0}

/* 场景卡 */
.app-card{position:relative;border-radius:var(--radius);overflow:hidden;min-height:280px;display:flex;align-items:flex-end;
  color:#fff;background-size:cover;background-position:center;box-shadow:var(--shadow)}
.app-card::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,30,56,.20) 0%,rgba(8,30,56,.62) 55%,rgba(6,24,46,.94) 100%)}
.app-card .in{position:relative;z-index:2;padding:26px}
.app-card h3{color:#fff;font-size:19px;margin-bottom:8px;text-shadow:0 1px 8px rgba(0,0,0,.45)}
.app-card p{font-size:13.5px;color:#d6e6f6;margin:0;text-shadow:0 1px 6px rgba(0,0,0,.35)}
.app-card .go{margin-top:14px;font-size:13.5px;color:#8fe9ee;font-weight:600}

/* 数据条 */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;text-align:center}
.stat b{display:block;font-size:38px;color:var(--navy);line-height:1.2}
.stat b small{font-size:17px;font-weight:600}
.stat span{font-size:13.5px;color:var(--muted)}

/* 内页 banner */
.page-hero{position:relative;padding:110px 0 84px;background:var(--navy) center/cover no-repeat}
.page-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(6,26,50,.90),rgba(8,42,80,.52))}
.page-hero .wrap{position:relative;z-index:2}
.page-hero h1{color:#fff;font-size:40px;margin:14px 0 12px}
.page-hero p{color:#cfe1f3;max-width:720px;margin:0}
.crumb{position:relative;z-index:2;font-size:13px;color:#a9c4e0;display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}
.crumb a{color:#a9c4e0}.crumb a:hover{color:#fff}

/* 正文排版 */
.prose{max-width:900px}
.prose h2{font-size:26px;margin:38px 0 14px;padding-left:14px;border-left:4px solid var(--cyan)}
.prose h3{font-size:19px;margin:26px 0 10px}
.prose p{color:#37424f}
.prose ul,.prose ol{padding-left:22px;color:#37424f;margin:0 0 16px}
.prose li{margin-bottom:8px}
.prose table{width:100%;border-collapse:collapse;margin:16px 0 22px;font-size:14.5px}
.prose th,.prose td{border:1px solid var(--line);padding:11px 14px;text-align:left}
.prose th{background:#eef5fc;color:var(--navy);font-weight:600;white-space:nowrap}
.prose tbody tr:nth-child(even){background:#fafcfe}
.note{background:#fff8ec;border:1px solid #f7e2c0;border-left:4px solid var(--accent);border-radius:10px;padding:16px 20px;font-size:14px;color:#6b5330}
.faq details{border:1px solid var(--line);border-radius:12px;padding:18px 22px;margin-bottom:12px;background:#fff}
.faq summary{cursor:pointer;font-weight:600;color:var(--navy);font-size:16px;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";float:right;color:var(--blue);font-weight:400}
.faq details[open] summary::after{content:"–"}
.faq .a{padding-top:12px;color:#42505f;font-size:14.5px}

/* 侧栏布局 */
.two-col{display:grid;grid-template-columns:1fr 330px;gap:52px;align-items:start}
.side-card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:24px;margin-bottom:20px}
.side-card h4{font-size:16px;margin-bottom:14px}
.side-card ul{list-style:none;padding:0;margin:0}
.side-card li{padding:9px 0;border-bottom:1px dashed var(--line);font-size:14px}
.side-card li:last-child{border:0}
.side-card li a{color:#3d4a58}.side-card li a:hover{color:var(--blue)}
.side-cta{background:linear-gradient(160deg,var(--navy),#124a86);color:#fff;border-radius:var(--radius);padding:26px}
.side-cta h4{color:#fff;font-size:17px}
.side-cta p{color:#c6dcf1;font-size:13.5px}
.side-cta .btn{width:100%;justify-content:center;margin-top:8px}

/* 表单 */
.form-band{background:linear-gradient(120deg,var(--navy),#0d3f78);color:#fff;border-radius:20px;padding:44px;display:grid;
  grid-template-columns:.9fr 1.1fr;gap:44px;align-items:center}
.form-band h2{color:#fff;font-size:28px;margin-bottom:12px}
.form-band p{color:#c6dcf1;font-size:14.5px}
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.form-grid .full{grid-column:1/-1}
.field{display:flex;flex-direction:column;gap:6px}
.field label{font-size:12.5px;color:#bcd3ea}
.field input,.field select,.field textarea{width:100%;padding:12px 14px;border-radius:10px;border:1px solid rgba(255,255,255,.24);
  background:rgba(255,255,255,.10);color:#fff;font-size:14px;font-family:inherit;outline:none}
.field input::placeholder,.field textarea::placeholder{color:#9fbcd8}
.field input:focus,.field select:focus,.field textarea:focus{border-color:#8fe9ee;background:rgba(255,255,255,.16)}
.field select option{color:#17202b}
.form-tip{font-size:12px;color:#9fbcd8;margin-top:10px}

/* 计算器 */
.calc{background:#fff;border:1px solid var(--line);border-radius:18px;padding:30px;box-shadow:var(--shadow)}
.calc .row{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px}
.calc .field label{color:var(--muted)}
.calc .field input,.calc .field select{background:#f7fafd;border-color:var(--line);color:var(--ink)}
.calc .out{background:linear-gradient(120deg,#eef7ff,#e8f7f8);border:1px solid #d7ebf7;border-radius:12px;padding:20px;margin-top:18px}
.calc .out b{font-size:30px;color:var(--blue)}
.calc .out span{font-size:13.5px;color:var(--muted)}

/* 新闻 */
.news-item{display:grid;grid-template-columns:110px 1fr auto;gap:24px;align-items:center;padding:22px 0;border-bottom:1px solid var(--line)}
.news-date{color:var(--muted);font-size:13px;text-align:center}
.news-date b{display:block;font-size:26px;color:var(--navy);line-height:1.1}
.news-item h3{font-size:17px}
.news-item p{font-size:13.5px;color:var(--muted);margin:6px 0 0}

/* 页脚 */
.footer{background:#071d38;color:#a9c0d8;padding:64px 0 0;font-size:14px}
.footer .cols{display:grid;grid-template-columns:1.6fr 1fr 1fr 1.2fr;gap:44px;padding-bottom:44px}
.footer h5{color:#fff;font-size:15px;margin:0 0 18px;font-weight:600}
.footer a{color:#a9c0d8}.footer a:hover{color:#fff}
.footer ul{list-style:none;padding:0;margin:0}
.footer li{padding:6px 0;font-size:13.5px}
.footer .about p{font-size:13.5px;line-height:1.9;color:#93aec9}
.footer .contact-line{display:flex;align-items:center;gap:8px;font-size:13.5px;margin-bottom:8px;color:#c3d6e9}
.footer .contact-line svg{width:15px;height:15px;flex-shrink:0;opacity:.8}
.idx{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:20px 24px;margin-bottom:34px}
.idx b{color:#fff;font-size:13.5px;letter-spacing:.08em;display:block;margin-bottom:10px}
.idx-links{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:12.5px;color:#8fabc6}
.idx-links a{color:#8fabc6}
.copy{border-top:1px solid rgba(255,255,255,.08);padding:20px 0;font-size:12.5px;color:#7d97b2;display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}

/* 漂浮客服 */
.cs{position:fixed;right:18px;bottom:88px;z-index:80;display:flex;flex-direction:column;gap:10px}
.cs-item{position:relative;width:56px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center;
  box-shadow:0 10px 24px rgba(10,42,82,.22);cursor:pointer;transition:.25s;color:#fff}
.cs-item svg{width:24px;height:24px}
.cs-item:hover{transform:translateX(-4px)}
.cs-tel{background:linear-gradient(135deg,var(--blue),var(--cyan))}
.cs-wx{background:linear-gradient(135deg,#33b96b,#1e9e55)}
.cs-wa{background:linear-gradient(135deg,#2bc26a,#17a35a)}
.cs-top{background:#fff;color:var(--navy);border:1px solid var(--line);opacity:0;pointer-events:none}
.cs-top.show{opacity:1;pointer-events:auto}
.cs-pop{position:absolute;right:70px;top:50%;transform:translateY(-50%) scale(.96);background:#fff;border-radius:12px;
  box-shadow:var(--shadow-lg);padding:14px;opacity:0;visibility:hidden;transition:.2s;width:max-content;color:var(--ink);font-size:13px}
.cs-item:hover .cs-pop{opacity:1;visibility:visible;transform:translateY(-50%) scale(1)}
.cs-pop img{width:140px;height:140px;object-fit:contain;border-radius:8px}
.cs-pop b{display:block;color:var(--navy);margin-bottom:6px}

/* 移动端抽屉 */
.drawer{position:fixed;inset:0;background:rgba(7,29,56,.5);z-index:90;opacity:0;visibility:hidden;transition:.25s}
.drawer.on{opacity:1;visibility:visible}
.drawer .panel{position:absolute;right:0;top:0;bottom:0;width:86%;max-width:360px;background:#fff;padding:22px;overflow:auto}
.drawer .panel h4{font-size:18px;margin:6px 0 14px}
.drawer .g-list a{display:block;padding:12px 4px;border-bottom:1px solid var(--line);font-size:15px;color:#26313d}
.drawer .sub a{padding:9px 4px 9px 16px;font-size:13.5px;color:var(--muted);border-bottom:1px dashed #eef2f7}

/* 滚动出现 */
.reveal{opacity:1;transform:none}
.reveal.in{opacity:1;transform:none}

/* 响应式 */
@media (max-width:1360px){.head-phone{display:none}}
@media (max-width:1080px){
  .nav,.head-cta .head-phone{display:none}
  .burger{display:flex}
  .hero h1{font-size:40px}
  .freq-strip .wrap{grid-template-columns:repeat(2,1fr)}
  .grid.g4{grid-template-columns:repeat(2,1fr)}
  .grid.g3{grid-template-columns:repeat(2,1fr)}
  .feats{grid-template-columns:repeat(2,1fr)}
  .two-col{grid-template-columns:1fr}
  .form-band{grid-template-columns:1fr;padding:30px}
  .footer .cols{grid-template-columns:1fr 1fr;gap:32px}
  .stats{grid-template-columns:repeat(2,1fr)}
}
@media (max-width:720px){
  body{font-size:15px;overflow-x:hidden}
  .head-cta{display:none}
  .hero-slides .slide{inset:0}
  .sec{padding:52px 0}
  .wrap{padding:0 18px}
  .sec-head h2{font-size:26px}
  .hero{min-height:520px}
  .hero h1{font-size:30px}
  .hero .sub{font-size:15.5px}
  .hero .facts{gap:22px;margin-top:32px}
  .hero .facts b{font-size:23px}
  .freq-strip{margin-top:-30px}
  .freq-strip .wrap{grid-template-columns:1fr;gap:12px}
  .grid.g2,.grid.g3,.grid.g4{grid-template-columns:1fr}
  .feats{grid-template-columns:1fr}
  .page-hero{padding:76px 0 56px}
  .page-hero h1{font-size:28px}
  .form-grid{grid-template-columns:1fr}
  .news-item{grid-template-columns:1fr;gap:8px}
  .news-date{text-align:left}
  .footer .cols{grid-template-columns:1fr}
  .topbar{font-size:11.5px}
  .topbar .wrap{height:34px;gap:8px;flex-wrap:nowrap}
  .topbar .tb-left{gap:10px;flex-wrap:nowrap;overflow:hidden}
  .topbar .tb-left>*:not(:first-child){display:none}
  .topbar .tb-right>span{display:none}
  .topbar .tb-left a{white-space:nowrap}
  .freq-strip{margin-top:-6px}
  .hero .facts{padding-right:52px}
  .hero-nav{bottom:14px}
  .freq-card{padding:14px 16px}
  .freq-card .hz{width:66px;height:66px;font-size:17px}
  .float-box{right:10px;gap:8px}
  .float-box a{width:40px;height:40px}
  .prose h2{font-size:22px}
  .prose table,.calc table{display:block;overflow-x:auto;white-space:normal}
  .prose th{white-space:normal}
  .p-body h3{font-size:17px}
  .two-col>aside{order:2}
  .cs{bottom:70px;right:12px}
  .cs-item{width:50px;height:50px}
}
""".strip()

JS = r"""
(function(){
  // 移动端抽屉
  var burger=document.querySelector('.burger'),drawer=document.querySelector('.drawer');
  if(burger&&drawer){
    burger.addEventListener('click',function(){drawer.classList.add('on');});
    drawer.addEventListener('click',function(e){if(e.target===drawer||e.target.closest('.close'))drawer.classList.remove('on');});
  }
  // 首屏轮播
  var slides=[].slice.call(document.querySelectorAll('.hero .slide')),
      dots=[].slice.call(document.querySelectorAll('.hero .dots i')),idx=0;
  function go(n){slides.forEach(function(s,i){s.classList.toggle('on',i===n);});dots.forEach(function(d,i){d.classList.toggle('on',i===n);});idx=n;}
  if(slides.length>1){
    dots.forEach(function(d,i){d.addEventListener('click',function(){go(i);});});
    setInterval(function(){go((idx+1)%slides.length);},5600);
  }
  // 滚动出现
  // 内容默认可见：不依赖 JS 也能完整阅读，这里只做轻量标记
  [].slice.call(document.querySelectorAll('.reveal')).forEach(function(el){el.classList.add('in');});
  // 回到顶部
  var top=document.querySelector('.cs-top');
  if(top){
    window.addEventListener('scroll',function(){top.classList.toggle('show',window.scrollY>600);});
    top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
  }
  // 功率选型计算器
  var calc=document.getElementById('calc');
  if(calc){
    var kW=document.getElementById('c-kw'),pf=document.getElementById('c-pf'),
        load=document.getElementById('c-load'),out=document.getElementById('c-out'),
        outKva=document.getElementById('c-kva'),outKw=document.getElementById('c-kwout');
    function run(){
      var k=parseFloat(kW.value)||0,p=parseFloat(pf.value)||0.8,f=parseFloat(load.value)||1;
      if(k<=0){outKva.textContent='—';outKw.textContent='请输入负载额定功率';return;}
      var kva=k/p*f, kw=k*f;
      outKva.textContent=kva.toFixed(1)+' kVA';
      outKw.textContent='建议电源容量 '+Math.ceil(kva/5)*5+' kVA（含裕量），对应视在功率 '+kva.toFixed(1)+' kVA';
    }
    [kW,pf,load].forEach(function(el){if(el)el.addEventListener('input',run);});
    run();
  }
  // 表单：记录来源页
  [].slice.call(document.querySelectorAll('form.inquiry')).forEach(function(f){
    var src=f.querySelector('input[name=_source]');
    if(src)src.value=location.href;
  });
})();
""".strip()

LANG_REDIRECT_JS = r"""
// 按 IP / 语言环境自动进入英文站
(function(){
  if(location.pathname!=='/'&&location.pathname!=='/index.html')return;
  if(/[?&](zh|cn)=1/.test(location.search))return;
  if(sessionStorage.getItem('lang-checked'))return;
  sessionStorage.setItem('lang-checked','1');
  var nav=(navigator.language||'').toLowerCase();
  var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');
  if(nav && nav.indexOf('zh')!==0 && tz.indexOf('Shanghai')<0){ location.replace('/en/'); }
})();
""".strip()


def head(title, desc, keywords, canonical, extra_jsonld="", root="/", banner=None):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{keywords}">
<link rel="canonical" href="{SITE}{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{COMPANY}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:image" content="{SITE}/assets/img/products/p-50to60.webp">
<meta property="og:locale" content="zh_CN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/img/products/p-50to60.webp">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0b2b4a">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{root}assets/img/favicon.png" sizes="64x64">
<link rel="apple-touch-icon" href="{root}assets/img/favicon.png">
<link rel="stylesheet" href="{root}assets/css/style.css">
{extra_jsonld}
</head>
<body>
"""


def icn(name, root="/"):
    """统一图标：引用 assets/img/icons.svg 精灵，替代每页重复内联 SVG。"""
    return f'<svg class="icn" aria-hidden="true"><use href="{root}assets/img/icons.svg#{name}"></use></svg>'


def topbar(root="/", lang="cn"):
    if lang == "cn":
        switch = f'<a class="lang-switch" href="{root}en/">EN / English</a>'
        left = (f'<a class="tb-contact">{FLOAT_SVG["phone"]} 销售热线 {PHONE_SHOW}</a>'
                f'<a class="tb-contact">{FLOAT_SVG["mail"]} {EMAIL}</a>')
    else:
        switch = f'<a class="lang-switch" href="{root}">中文</a>'
        left = (f'<a class="tb-contact">{FLOAT_SVG["phone"]} +86 158 2009 0586</a>'
                f'<a class="tb-contact">{FLOAT_SVG["mail"]} {EMAIL}</a>')
    return f'<div class="topbar"><div class="wrap"><div class="tb-left">{left}</div><div class="tb-right"><span>山东 · 济南</span>{switch}</div></div></div>'


def header(root="/", lang="cn"):
    nav = NAV if lang == "cn" else NAV_EN
    items = []
    for name, href, subs in nav:
        dd = ""
        if subs:
            dd = '<div class="dropdown">' + "".join(f'<a href="{root}{s[1].lstrip("/")}">{s[0]}</a>' for s in subs) + "</div>"
        items.append(f'<li><a href="{root}{href.lstrip("/")}">{name}</a>{dd}</li>')
    cta = ('<a class="btn btn-primary" href="' + root + 'contact.html">获取选型方案</a>' if lang == "cn"
           else '<a class="btn btn-primary" href="' + root + 'en/contact.html">Get a Quote</a>')
    phone_label = "7×24 技术咨询" if lang == "cn" else "24/7 Support"
    drawer = []
    for name, href, subs in nav:
        drawer.append(f'<a href="{root}{href.lstrip("/")}">{name}</a>')
        for s in subs:
            drawer.append(f'<a href="{root}{s[1].lstrip("/")}">{s[0]}</a>')
    drawer_html = f"""
<div class="drawer"><div class="panel">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
    <b style="color:var(--navy);font-size:17px">{'科嘉电气' if lang=='cn' else 'KJ Electric'}</b>
    <a class="close" style="font-size:22px;color:var(--muted);cursor:pointer">×</a>
  </div>
  <div class="g-list">{"".join(drawer[:len(drawer)//2])}</div>
  <h4 style="margin-top:18px">{'更多栏目' if lang=='cn' else 'More'}</h4>
  <div class="g-list sub">{"".join(drawer[len(drawer)//2:])}</div>
</div></div>"""
    return f"""<div class="header"><div class="wrap">
  <a class="brand" href="{root}{'en/' if lang=='en' else ''}">
    <img src="{root}assets/img/logo.webp" width="148" height="40" alt="{COMPANY if lang=='cn' else 'KJ Electric'}" decoding="async">
    <span class="bt"><b>{'科嘉电气' if lang=='cn' else 'KJ ELECTRIC'}</b><span>{SLOGAN if lang=='cn' else SLOGAN_EN}</span></span>
  </a>
  <ul class="nav">{''.join(items)}</ul>
  <div class="head-cta">
    <div class="head-phone"><small>{phone_label}</small><b>{PHONE_SHOW if lang=='cn' else '+86 158 2009 0586'}</b></div>
    {cta}
    <button class="burger" aria-label="menu"><span></span></button>
  </div>
</div></div>{drawer_html}"""


def page_hero(title, sub, banner="banner-2.webp", crumb=(), root="/"):
    c = "".join(f'<a href="{root}{u.lstrip("/")}">{t}</a><span>/</span>' for t, u in crumb)
    return f"""<section class="page-hero" data-b="{banner}">
  <div class="wrap">
    <div class="crumb"><a href="{root}">首页</a><span>/</span>{c}</div>
    <h1>{title}</h1>
    <p>{sub}</p>
  </div>
</section>"""


def float_cs(root="/", lang="cn"):
    if lang == "cn":
        return f"""<div class="cs">
  <a class="cs-item cs-tel" href="tel:{PHONE}">{icn('phone', root)}<span class="cs-pop"><b>销售与技术咨询</b>{PHONE_SHOW}</span></a>
  <div class="cs-item cs-wx">{icn('wechat', root)}<span class="cs-pop"><b>微信扫码咨询</b><img src="{root}assets/img/wechat-qr.webp" alt="微信二维码"></span></div>
  <a class="cs-item cs-wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icn('wa', root)}<span class="cs-pop"><b>WhatsApp</b>{WHATSAPP}</span></a>
  <a class="cs-item cs-mail" href="{root}contact.html">{icn('mail', root)}<span class="cs-pop"><b>在线询盘</b>留言后 24 小时内回复</span></a>
  <div class="cs-item cs-top">{icn('top', root)}</div>
</div>"""
    return f"""<div class="cs">
  <a class="cs-item cs-tel" href="tel:+8615820090586">{icn('phone', root)}<span class="cs-pop"><b>Sales &amp; Support</b>+86 158 2009 0586</span></a>
  <div class="cs-item cs-wx">{icn('wechat', root)}<span class="cs-pop"><b>WeChat</b><img src="{root}assets/img/wechat-qr.webp" alt="WeChat QR"></span></div>
  <a class="cs-item cs-wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icn('wa', root)}<span class="cs-pop"><b>WhatsApp</b>{WHATSAPP}</span></a>
  <a class="cs-item cs-mail" href="{root}en/contact.html">{icn('mail', root)}<span class="cs-pop"><b>Inquiry</b>Reply within 24 hours</span></a>
  <div class="cs-item cs-top">{icn('top', root)}</div>
</div>"""


def inquiry_form(root="/", lang="cn"):
    if lang == "cn":
        return f"""<form class="form-grid inquiry" action="https://formsubmit.co/{EMAIL}" method="POST">
  <input type="hidden" name="_subject" value="官网询盘 - 变频变压电源站">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_source" value="">
  <div class="field"><label>称呼 / 公司</label><input name="称呼或公司" placeholder="如：王工 / 某某电气" required></div>
  <div class="field"><label>联系电话 / 邮箱</label><input name="联系方式" placeholder="手机号或邮箱" required></div>
  <div class="field"><label>需要的频率</label>
    <select name="频率">
      <option>50Hz（稳压稳频）</option><option>60Hz（出口设备用）</option>
      <option>50/60Hz 双频可切换</option><option>400Hz 航空中频</option>
      <option>100–2000Hz 宽频（注明具体频率）</option><option>还不确定，需要推荐</option>
    </select>
  </div>
  <div class="field"><label>输入 / 输出</label><input name="输入输出" placeholder="如：380V 50Hz 三相 → 480V 60Hz"></div>
  <div class="field"><label>功率需求</label><input name="功率" placeholder="如：60kVA / 200kW"></div>
  <div class="field"><label>负载类型 / 应用</label><input name="负载" placeholder="如：电机、压缩机、航空设备、感应加热"></div>
  <div class="field full"><label>补充说明</label><textarea name="说明" rows="3" placeholder="目的国、测试项目、交期、场地条件等"></textarea></div>
  <div class="full" style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
    <button class="btn btn-primary" type="submit">提交需求，24 小时内响应</button>
    <span class="form-tip">或直接致电 {PHONE_SHOW}（微信同号）</span>
  </div>
</form>"""
    return f"""<form class="form-grid inquiry" action="https://formsubmit.co/{EMAIL}" method="POST">
  <input type="hidden" name="_subject" value="Website Inquiry - Frequency Conversion Power Supply">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_source" value="">
  <div class="field"><label>Name / Company</label><input name="Name or Company" placeholder="Mr. Smith / ABC Ltd." required></div>
  <div class="field"><label>Email / Phone</label><input name="Contact" placeholder="Email or phone" required></div>
  <div class="field"><label>Frequency</label>
    <select name="Frequency">
      <option>60Hz (for export equipment)</option><option>50Hz (frequency &amp; voltage stabilized)</option>
      <option>50/60Hz dual</option><option>400Hz ground power</option>
      <option>100–2000Hz wideband</option><option>Not sure, please advise</option>
    </select>
  </div>
  <div class="field"><label>Input / Output</label><input name="Input Output" placeholder="e.g. 380V 50Hz 3ph → 480V 60Hz"></div>
  <div class="field"><label>Power</label><input name="Power" placeholder="e.g. 60kVA"></div>
  <div class="field"><label>Load / Application</label><input name="Load" placeholder="motor, compressor, avionics..."></div>
  <div class="field full"><label>Message</label><textarea name="Message" rows="3" placeholder="Destination country, test items, lead time..."></textarea></div>
  <div class="full" style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
    <button class="btn btn-primary" type="submit">Send Inquiry</button>
    <span class="form-tip">Or WhatsApp {WHATSAPP}</span>
  </div>
</form>"""


def footer(root="/", lang="cn"):
    if lang == "cn":
        nav_col = "".join(f'<li><a href="{root}{h.lstrip("/")}">{n}</a></li>' for n, h, _ in NAV[1:6])
        prod_col = "".join(f'<li><a href="{root}{p[1].lstrip("/")}">{p[0]}</a></li>' for p in NAV[1][2][:5])
        idx = f"""<div class="idx"><b>数据索引 / DATA INDEX</b>
      <div class="idx-links">
        <a href="{root}sitemap.xml">XML 站点地图</a>
        <a href="{root}llms.txt">LLMs.txt（AI 索引）</a>
        <a href="{root}llms-full.txt">LLMs-full 全量索引</a>
        <a href="{root}geo.json">GEO 结构化数据</a>
        <a href="{root}ai.txt">ai.txt（AI 抓取声明）</a>
        <a href="{root}robots.txt">robots.txt</a>
        <a href="{root}en/">English Site</a>
        <a href="{root}products/">产品矩阵</a>
        <a href="{root}news/all/page-1.html">文章总目录</a>
        <a href="{root}applications/">应用方案总览</a>
        <a href="{root}frequency/">频率知识库</a>
        <a href="{root}news/">新闻动态</a>
      </div>
      <div class="idx-links" style="margin-top:10px;color:#6f8dab">本站内容结构：产品（50Hz / 60Hz / 400Hz / 100–2000Hz）× 应用场景（出口测试、进口供电、航空、船舶、中频）× 频率知识，全部页面已提供结构化数据（JSON-LD）与 hreflang 双语标注，便于搜索引擎与 AI 检索引用。</div>
    </div>"""
        copy = f"© 2026 {COMPANY}　变频变压电源 · 频率转换专家　|　地址：{ADDR}"
        rights = "本站产品参数以出厂随机文件为准，最终规格以技术协议确认。"
    else:
        nav_col = "".join(f'<li><a href="{root}{h.lstrip("/")}">{n}</a></li>' for n, h, _ in NAV_EN[1:])
        prod_col = "".join(f'<li><a href="{root}{p[1].lstrip("/")}">{p[0]}</a></li>' for p in NAV_EN[1][2])
        idx = f"""<div class="idx"><b>DATA INDEX</b>
      <div class="idx-links">
        <a href="{root}sitemap.xml">XML Sitemap</a>
        <a href="{root}llms.txt">LLMs.txt</a>
        <a href="{root}geo.json">GEO data</a>
        <a href="{root}ai.txt">ai.txt</a>
        <a href="{root}robots.txt">robots.txt</a>
        <a href="{root}">中文站</a>
        <a href="{root}en/products/">All Products</a>
        <a href="{root}en/contact.html">Contact</a>
      </div></div>"""
        copy = f"© 2026 {COMPANY} (KJ Electric) · Frequency Conversion Power Supply"
        rights = "Specifications subject to the technical agreement; refer to the factory test report."
    return f"""<footer class="footer"><div class="wrap">
  <div class="cols">
    <div class="about">
      <h5>{COMPANY if lang=='cn' else 'Shandong Kejia Electric Co., Ltd.'}</h5>
      <p>{'专注变频变压电源与频率转换设备的研发制造，覆盖 50Hz / 60Hz / 400Hz 及 100–2000Hz 宽频段，为外贸出口设备、进口设备、航空地面保障、船舶岸电与中频工艺提供成套供电方案。' if lang=='cn' else 'Manufacturer of frequency conversion power supplies covering 50Hz, 60Hz, 400Hz and 100–2000Hz wideband, serving export equipment testing, imported machinery, aviation ground support, marine shore power and medium-frequency processes.'}</p>
      <div class="contact-line">{icn('phone', root)}{PHONE_SHOW if lang=='cn' else '+86 158 2009 0586'}</div>
      <div class="contact-line">{icn('mail', root)}{EMAIL}</div>
    </div>
    <div><h5>{'快速导航' if lang=='cn' else 'Navigation'}</h5><ul>{nav_col}</ul></div>
    <div><h5>{'核心产品' if lang=='cn' else 'Products'}</h5><ul>{prod_col}</ul></div>
    <div><h5>{'联系我们' if lang=='cn' else 'Contact'}</h5><ul>
      <li>{'地址：' if lang=='cn' else 'Address: '}{ADDR if lang=='cn' else 'No.1617 Century Ave, Zhangqiu, Jinan, China'}</li>
      <li>{'微信 / WhatsApp：' if lang=='cn' else 'WeChat / WhatsApp: '}{PHONE}</li>
      <li>{'邮箱：' if lang=='cn' else 'Email: '}{EMAIL}</li>
      <li>{'工作时间：周一至周六 8:30–17:30' if lang=='cn' else 'Working hours: Mon–Sat 8:30–17:30 (GMT+8)'}</li>
    </ul></div>
  </div>
  {idx}
  <div class="copy"><span>{copy}</span><span>{rights}</span></div>
</div></footer>
<script src="{root}assets/js/main.js" defer></script>
</body></html>"""


def org_jsonld(root="/"):
    data = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": COMPANY,
        "alternateName": "KJ Electric",
        "url": SITE + "/",
        "logo": SITE + "/assets/img/logo.png",
        "telephone": "+86-" + PHONE,
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressCountry": "CN",
                    "addressRegion": "山东省", "addressLocality": "济南市章丘区",
                    "streetAddress": "世纪大道1617号"},
        "description": "变频变压电源、50Hz/60Hz 频率转换电源、400Hz 中频航空电源、100–2000Hz 宽频电源制造商。",
        "sameAs": [SITE],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def website_jsonld(root="/"):
    data = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": COMPANY,
        "url": SITE + "/",
        "inLanguage": "zh-CN",
        "publisher": {"@type": "Organization", "name": COMPANY, "url": SITE + "/"},
        "potentialAction": {
            "@type": "SearchAction",
            "target": {"@type": "EntryPoint",
                       "urlTemplate": SITE + "/search.html?q={search_term_string}"},
            "query-input": "required name=search_term_string",
        },
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def howto_jsonld(name, steps, total_min=None):
    data = {"@context": "https://schema.org", "@type": "HowTo", "name": name,
            "step": [{"@type": "HowToStep", "position": i + 1, "name": s[:60], "text": s}
                     for i, s in enumerate(steps)]}
    if total_min:
        data["totalTime"] = "PT%dM" % total_min
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def breadcrumb_jsonld(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                                 "item": SITE + u} for i, (n, u) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def product_jsonld(name, desc, url, img, brand=COMPANY):
    data = {"@context": "https://schema.org", "@type": "Product", "name": name,
            "description": desc, "url": SITE + url, "image": SITE + img,
            "brand": {"@type": "Brand", "name": brand},
            "manufacturer": {"@type": "Organization", "name": COMPANY},
            "offers": {"@type": "Offer", "availability": "https://schema.org/InStock",
                       "priceCurrency": "CNY", "price": "0",
                       "url": SITE + url,
                       "seller": {"@type": "Organization", "name": COMPANY}}}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def faq_jsonld(pairs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

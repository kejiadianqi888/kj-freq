# -*- coding: utf-8 -*-
"""生成整站 HTML。"""
ROBOTS_INLINE = "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\nUser-agent: OAI-SearchBot\nAllow: /\nUser-agent: ChatGPT-User\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\nUser-agent: Applebot-Extended\nAllow: /\nUser-agent: Amazonbot\nAllow: /\nUser-agent: meta-externalagent\nAllow: /\nUser-agent: CCBot\nAllow: /\n\nSitemap: %s/sitemap.xml\n"
import os, json, shutil
import tpl as T
import content_cn as C

OUT = os.environ.get("SITE_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")


# ---------- 通用组件 ----------
def head(page, root, extra=""):
    return T.head(page["title"], page["desc"], page["keywords"], "/" + page["path"], extra, root)


def shell(page, root, body, extra_jsonld="", lang="cn"):
    h = T.head(page["title"], page["desc"], page["keywords"], "/" + page["path"], extra_jsonld, root)
    return (h + T.topbar(root, lang) + T.header(root, lang) + body +
            T.footer(root, lang) + T.float_cs(root, lang))


def prod_card(p, root):
    chips = "".join(f"<i>{c}</i>" for c in p.get("chips", []))
    return f"""<a class="p-card reveal" href="{root}products/{p['slug']}.html">
  <div class="p-media"><img src="{root}assets/img/products/{p['img']}" alt="{p['name']}" loading="lazy" decoding="async" width="1000" height="750"></div>
  <div class="p-body"><h3>{p['name']}</h3><p>{p['short']}</p><div class="chips">{chips}</div>
    <span class="p-more">了解详情与参数</span></div></a>"""


def app_card(a, root):
    return f"""<a class="app-card reveal" href="{root}applications/{a['slug']}.html">
  <img src="{root}assets/img/gallery/{a['img']}" alt="{a['name']}" loading="lazy" decoding="async" width="1100" height="733">
  <div class="in"><h3>{a['name']}</h3><p>{a['sub']}</p><div class="go">查看方案 →</div></div></a>"""


def form_band(root, lang="cn", title="把工况告诉我们，24 小时内出方案与报价",
              text="填得越具体，方案越准：目的国、额定电压与频率、负载类型、容量、交期。也可以直接打电话或加微信。"):
    return f"""<section class="sec"><div class="wrap"><div class="form-band reveal">
  <div><h2>{title}</h2><p>{text}</p>
    <p style="margin-top:18px;color:#8fe9ee;font-size:15px">销售与技术咨询：{T.PHONE_SHOW}<br>邮箱：{T.EMAIL}</p></div>
  <div>{T.inquiry_form(root, lang)}</div>
</div></div></section>"""


# ---------- 各类型页面 ----------
def render_home(root=""):
    p = [x for x in C.PAGES if x["path"] == "index.html"][0]
    prods = C.PRODUCTS[:6]
    apps = C.APPS
    _bs = ["banner-3.webp", "banner-5.webp", "banner-4.webp"]
    slides = "\n".join(
        f'<div class="slide{" on" if i == 0 else ""}">'
        f'<img src="{root}assets/img/banners/{b}" srcset="{root}assets/img/banners/{b[:-5]}-m.webp 900w, {root}assets/img/banners/{b} 1600w" '
        f' sizes="100vw" alt="科嘉变频变压电源" width="1600" height="633" '
        f'{"fetchpriority=\"high\" decoding=\"async\"" if i == 0 else "loading=\"lazy\" decoding=\"async\""}>'
        f'</div>'
        for i, b in enumerate(_bs))
    dots = "".join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(3))

    body = f"""
<section class="hero">
  <div class="slides">{slides}</div>
  <div class="wrap">
    <span class="eyebrow">50Hz · 60Hz · 400Hz · 100–2000Hz</span>
    <h1>把电压和频率<br><em>同时</em>做到你要的样子</h1>
    <p class="sub">外贸出口设备要 60Hz 做厂内测试，进口设备要降到 50Hz 才能在国内电网运行，航空与中频工艺要 400Hz 到 2000Hz 的特殊频率——一台变频变压电源，把这些错配一次性解决。</p>
    <div class="acts">
      <a class="btn btn-primary" href="{root}products/">查看产品与参数 <span style="opacity:.8">→</span></a>
      <a class="btn btn-ghost" href="{root}selection.html">三步完成选型</a>
    </div>
    <div class="facts">
      <div><b>1–500<span style="font-size:16px">kVA</span></b><span>单机容量，可并机扩容</span></div>
      <div><b>45–2000<span style="font-size:16px">Hz</span></b><span>频率连续可调</span></div>
      <div><b>0–520<span style="font-size:16px">V</span></b><span>电压任意设定</span></div>
      <div><b>7×24</b><span>产线连续带载运行</span></div>
    </div>
  </div>
  <div class="dots">{dots}</div>
</section>

<div class="freq-strip"><div class="wrap">
  <a class="freq-card" href="{root}products/50hz-to-60hz.html">
    <div class="hz">60<small>Hz</small></div><div><b>50Hz 转 60Hz</b><span>出口设备出厂测试<br>目的国电网一致</span></div></a>
  <a class="freq-card" href="{root}products/60hz-to-50hz.html">
    <div class="hz">50<small>Hz</small></div><div><b>60Hz 转 50Hz</b><span>进口设备国内供电<br>降频并稳压</span></div></a>
  <a class="freq-card" href="{root}products/400hz.html">
    <div class="hz">400<small>Hz</small></div><div><b>航空中频电源</b><span>机库与维修基地<br>115/200V 三相四线</span></div></a>
  <a class="freq-card" href="{root}products/100-2000hz.html">
    <div class="hz w">100–2000<small>Hz</small></div><div><b>宽频工艺电源</b><span>感应加热 / 超声<br>中频变压器测试</span></div></a>
</div></div>

<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">PRODUCTS</span><h2>按频率段选产品</h2>
    <p>每个频率段背后是一类负载和一套验收标准，选型逻辑写在各产品页里。</p></div>
  <div class="grid g3">{"".join(prod_card(x, root) for x in prods)}</div>
  <div style="text-align:center;margin-top:36px"><a class="btn btn-line" href="{root}products/">查看全部产品线</a></div>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">WHY KJ</span><h2>为什么选科嘉的变频变压电源</h2>
    <p>不是把变频器装进柜子，而是按“电压 + 频率 + 负载”三件事重新设计的电源。</p></div>
  <div class="feats">
    <div class="feat reveal"><div class="ic"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h6l-1 8 9-12h-6l1-8z"/></svg></div>
      <b>电压频率独立设定</b><p>不是 V/f 联动，输出电压与频率分别可调，按目的国电网整机标定。</p></div>
    <div class="feat reveal"><div class="ic"><svg viewBox="0 0 24 24"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></div>
      <b>纯正弦波输出</b><p>可带变压器、开关电源、伺服与精密仪器，不产生 PWM 脉冲带来的过热与误动作。</p></div>
    <div class="feat reveal"><div class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h6"/></svg></div>
      <b>整机按目的国定制</b><p>120V/60Hz、220V/60Hz、440V/60Hz、480V/60Hz 等组合，出厂前按目标制式标定与测试。</p></div>
    <div class="feat reveal"><div class="ic"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></div>
      <b>连续带载与并机</b><p>产线 7×24 运行，单机 1–500kVA，多台并机扩容并可做 N+1 备用。</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">APPLICATIONS</span><h2>按场景找方案</h2>
    <p>同一台电源，出口测试、进口供电、航空保障与中频工艺的选型重点完全不同。</p></div>
  <div class="grid g3">{"".join(app_card(a, root) for a in apps[:3])}</div>
  <div class="grid g2" style="margin-top:24px">{"".join(app_card(a, root) for a in apps[3:])}</div>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="grid g4 stats">
    <div class="stat reveal"><b>1–500<small>kVA</small></b><span>单机容量范围</span></div>
    <div class="stat reveal"><b>45–2000<small>Hz</small></b><span>频率调节范围</span></div>
    <div class="stat reveal"><b>4<small>大频段</small></b><span>50 / 60 / 400 / 宽频</span></div>
    <div class="stat reveal"><b>24<small>h</small></b><span>询盘响应时间</span></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">FACTORY</span><h2>车间与出厂检验</h2>
    <p>整机装配、老化测试、出厂检验都在自有车间完成，图为准实拍。</p></div>
  <div class="grid g3">
    {"".join(f'<div class="p-card reveal" style="overflow:hidden"><div class="p-media" style="aspect-ratio:3/2"><img src="{root}assets/img/gallery/{g}" alt="科嘉电气车间" loading="lazy" style="object-fit:cover"></div></div>' for g in ["g-workshop-1.webp", "g-test-2.webp", "g-row-1.webp", "g-test-6.webp", "g-workshop-4.webp", "g-case.webp"])}
  </div>
  <div style="text-align:center;margin-top:36px"><a class="btn btn-line" href="{root}about.html">了解科嘉电气</a></div>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">KNOWLEDGE</span><h2>先把频率搞明白，再谈选型</h2>
    <p>四篇基础文章，覆盖客户最常问的四个问题。</p></div>
  <div class="grid g4">
    {"".join(f'<a class="p-card reveal" href="{root}frequency/{a["slug"]}.html"><div class="p-body"><h3 style="font-size:17px">{a["name"]}</h3><p>{a["desc"][:60]}…</p><span class="p-more">阅读</span></div></a>' for a in C.ARTICLES)}
  </div>
</div></section>

{form_band(root)}
"""
    extra = T.org_jsonld("/") + T.website_jsonld("/") + T.breadcrumb_jsonld([("首页", "/")])
    return shell(p, root, body, extra)


def render_products_index(root=""):
    p = [x for x in C.PAGES if x["path"] == "products/index.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("产品中心", "/products/")], root)
    body += f"""
<section class="sec"><div class="wrap">
  <div class="grid g3">{"".join(prod_card(x, root) for x in C.PRODUCTS)}</div>
  <div class="note" style="margin-top:32px">还需要别的组合？50Hz 与 60Hz 之外，常见的 100Hz、200Hz、500Hz、1000Hz、2000Hz 以及 45–2000Hz 全频扫频都可按项目定制；大功率场合可用多台并机扩容。</div>
</div></section>
<section class="sec alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">SELECTION</span><h2>怎么在六条产品线里选对一台</h2></div>
  <div class="feats">
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">01</b></div><b>先定频率</b><p>输出要 50、60、400 还是某个中频点？决定产品线。</p></div>
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">02</b></div><b>再定电压</b><p>按目的国或设备铭牌确定输出电压，含三相/单相与线电压。</p></div>
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">03</b></div><b>最后定容量</b><p>按负载类型乘裕量系数，电机类按 1.5–2 倍。</p></div>
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">04</b></div><b>确认现场</b><p>进线容量、安装位置、散热与接地条件。</p></div>
  </div>
</div></section>
{form_band(root)}
"""
    return shell(p, root, body, T.org_jsonld("/products/") + T.breadcrumb_jsonld([("首页", "/"), ("产品中心", "/products/")]))


def render_detail(p, root):
    prod = p.get("product")
    img = prod["img"] if prod else p.get("img", "g-test-1.webp")
    if prod:
        head_img = f'<div class="p-card" style="overflow:hidden;margin-bottom:26px"><div class="p-media"><img src="{root}assets/img/products/{img}" alt="{prod["name"]}" fetchpriority="high" decoding="async" width="1000" height="750"></div></div>'
        others = [x for x in C.PRODUCTS if x["slug"] != prod["slug"]]
        jsonld = T.product_jsonld(prod["name"], p["desc"], "/" + p["path"], f"/assets/img/products/{img}")
        side_list = "".join(f'<li><a href="{root}products/{x["slug"]}.html">{x["name"]}</a></li>' for x in others)
        title_side = "同系列产品"
    else:
        head_img = f'<div class="p-card" style="overflow:hidden;margin-bottom:26px"><div class="p-media" style="aspect-ratio:3/2"><img src="{root}assets/img/gallery/{img}" alt="{p["h1"]}" style="object-fit:cover"></div></div>'
        jsonld = ""
        side_list = "".join(f'<li><a href="{root}applications/{x["slug"]}.html">{x["name"]}</a></li>' for x in C.APPS)
        title_side = "相关应用方案"
    crumb_pairs = p["crumb"]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], crumb_pairs[:-1], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div>
    {head_img}
    <div class="prose">{p['body']}</div>
  </div>
  <aside>
    <div class="side-card"><h4>{title_side}</h4><ul>{side_list}</ul></div>
    <div class="side-cta"><h4>要一份具体方案？</h4>
      <p>把频率、电压、功率和负载发过来，工程师按工况回复配置与报价。</p>
      <a class="btn btn-primary" href="{root}contact.html">在线询盘</a>
      <p style="margin-top:14px;font-size:13px">电话 / 微信：{T.PHONE_SHOW}</p></div>
    <div class="side-card" style="text-align:center"><h4>微信扫码咨询</h4>
      <img src="{root}assets/img/wechat-qr.webp" alt="微信二维码" style="width:170px;margin:0 auto;border-radius:8px"></div>
  </aside>
</div></div></section>
{form_band(root)}
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/")] + [(n, u) for n, u in crumb_pairs]) + jsonld)


def render_apps_index(root=""):
    p = [x for x in C.PAGES if x["path"] == "applications/index.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("应用方案", "/applications/")], root)
    body += f"""
<section class="sec"><div class="wrap">
  <div class="grid g2">{"".join(app_card(a, root) for a in C.APPS)}</div>
</div></section>
<section class="sec alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">MORE</span><h2>其他常见场景</h2>
    <p>下面这些需求也常遇到，可按工况定制配置。</p></div>
  <div class="grid g3">
    <div class="p-card"><div class="p-body"><h3>光伏逆变器与储能 PCS 测试</h3><p>按 50Hz/60Hz 双制式做并网认证测试，需要电网模拟与电压跌落能力。</p></div></div>
    <div class="p-card"><div class="p-body"><h3>电机与压缩机测试产线</h3><p>双频测试台、堵转与空载测试、连续老化，要求节拍与切换时间。</p></div></div>
    <div class="p-card"><div class="p-body"><h3>实验室与第三方认证</h3><p>频率与电压可编程、扫频与暂态模拟，配套校准与记录。</p></div></div>
  </div>
</div></section>
{form_band(root)}
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("应用方案", "/applications/")]))


def render_freq_index(root=""):
    p = [x for x in C.PAGES if x["path"] == "frequency/index.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("频率知识库", "/frequency/")], root)
    cards = "".join(
        f'<a class="p-card reveal" href="{root}frequency/{a["slug"]}.html"><div class="p-body"><h3>{a["name"]}</h3><p>{a["desc"][:70]}…</p><span class="p-more">阅读全文</span></div></a>'
        for a in C.ARTICLES)
    body += f"""
<section class="sec"><div class="wrap">
  <div class="prose" style="max-width:1000px;margin-bottom:42px">
    <h2>频率谱：一张表看懂每个频段用在哪</h2>
    <table>
      <thead><tr><th>频段</th><th>谁在用</th><th>为什么是这个频率</th></tr></thead>
      <tbody>
        <tr><td>50Hz</td><td>中国、欧洲多数国家、澳大利亚、印度</td><td>历史形成的电网标准，兼顾变压器体积与线路损耗</td></tr>
        <tr><td>60Hz</td><td>美国、加拿大、日本西部、韩国、沙特、巴西</td><td>同样历史成因，电机可做得更紧凑</td></tr>
        <tr><td>100–200Hz</td><td>特种电机、振动台、低频变压器</td><td>需要更低频的机械往复或特殊励磁</td></tr>
        <tr><td>400Hz</td><td>航空器、军工、雷达</td><td>频率升高使铁芯与电机大幅减重</td></tr>
        <tr><td>400–1000Hz</td><td>感应加热、超声、中频变压器</td><td>与加热层深、换能器谐振匹配</td></tr>
        <tr><td>1000–2000Hz</td><td>表面淬火、小件加热、特殊负载</td><td>浅层快速加热，热影响区小</td></tr>
      </tbody>
    </table>
  </div>
  <div class="grid g2">{cards}</div>
</div></section>
{form_band(root)}
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("频率知识库", "/frequency/")]))


def render_selection(root=""):
    p = [x for x in C.PAGES if x["path"] == "selection.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("选型与下载", "/selection.html")], root)
    body += f"""
<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">STEP BY STEP</span><h2>三步选型</h2></div>
  <div class="feats" style="margin-bottom:56px">
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">01</b></div><b>定频率</b><p>目的国电网频率或设备铭牌频率；测试台需要多制式就选双频。</p></div>
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">02</b></div><b>定电压</b><p>按目的国额定电压或设备铭牌，注意单相/三相与线电压。</p></div>
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">03</b></div><b>定容量</b><p>额定功率乘裕量系数：阻性 1.1，感性 1.5–2，整流类 1.3–1.5。</p></div>
    <div class="feat"><div class="ic"><b style="color:var(--blue);font-size:18px">04</b></div><b>核现场</b><p>进线容量、安装空间、通风散热、接地条件与电缆长度。</p></div>
  </div>

  <div class="two-col">
    <div>
      <h2 style="font-size:26px;margin-bottom:16px">在线功率选型计算器</h2>
      <div class="calc" id="calc">
        <div class="row">
          <div class="field"><label>负载额定功率（kW）</label><input id="c-kw" type="number" min="0" step="0.1" value="30"></div>
          <div class="field"><label>功率因数</label><input id="c-pf" type="number" min="0.5" max="1" step="0.01" value="0.85"></div>
        </div>
        <div class="row">
          <div class="field"><label>负载类型（裕量系数）</label>
            <select id="c-load">
              <option value="1.1">阻性（加热、照明）1.1×</option>
              <option value="1.3">整流/开关电源类 1.3×</option>
              <option value="1.5">电机类（轻载启动）1.5×</option>
              <option value="1.8" selected>电机/压缩机（直接启动）1.8×</option>
              <option value="2">重载启动、多台同时启动 2×</option>
            </select></div>
          <div class="field"><label>同时使用系数</label><input id="c-co" type="number" min="0.3" max="1" step="0.05" value="1"></div>
        </div>
        <div class="out"><b id="c-kva">—</b><div><span id="c-kwout">请输入负载额定功率</span></div></div>
        <p class="form-tip" style="color:var(--muted)">计算为估算值，用于初步确定容量档位；精确配置请提交工况由工程师核算。</p>
      </div>

      <h2 style="font-size:26px;margin:44px 0 14px">常用对照表</h2>
      <table>
        <thead><tr><th>目的国 / 地区</th><th>电压</th><th>频率</th><th>推荐机型</th></tr></thead>
        <tbody>
          <tr><td>美国、加拿大</td><td>120/208/240/480V</td><td>60Hz</td><td>50Hz 转 60Hz 变频电源</td></tr>
          <tr><td>日本</td><td>100/200V</td><td>50/60Hz（东西部不同）</td><td>双频可切换机型</td></tr>
          <tr><td>韩国</td><td>220/380V</td><td>60Hz</td><td>50Hz 转 60Hz 变频电源</td></tr>
          <tr><td>沙特、阿联酋</td><td>127/220/380/400V</td><td>60Hz</td><td>50Hz 转 60Hz 变频电源</td></tr>
          <tr><td>巴西</td><td>127/220/380V</td><td>60Hz</td><td>50Hz 转 60Hz 变频电源</td></tr>
          <tr><td>欧洲多数国家</td><td>230/400V</td><td>50Hz</td><td>稳频稳压 / 60Hz 转 50Hz</td></tr>
        </tbody>
      </table>
      <p class="note">各国电压存在地区差异，实际以设备铭牌与目的国供电条件为准。</p>
    </div>
    <aside>
      <div class="side-card"><h4>资料下载</h4><ul>
        <li><a href="{root}assets/files/科嘉变频电源样本.pdf" download>科嘉变频电源产品样本（PDF）</a></li>
        <li><a href="{root}support.html">接线图与说明书</a></li>
        <li><a href="{root}frequency/">频率知识库</a></li>
      </ul></div>
      <div class="side-cta"><h4>不确定容量？</h4><p>把铭牌照片或设备清单发给我们，工程师直接算。</p>
        <a class="btn btn-primary" href="{root}contact.html">发工况给工程师</a></div>
    </aside>
  </div>
</div></section>
{form_band(root)}
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("选型与下载", "/selection.html")]))


def render_about(root=""):
    p = [x for x in C.PAGES if x["path"] == "about.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("关于科嘉", "/about.html")], root)
    gal = "".join(f'<div class="p-card reveal"><div class="p-media" style="aspect-ratio:3/2"><img src="{root}assets/img/gallery/{g}" loading="lazy" alt="科嘉电气车间"></div></div>'
                  for g in ["g-workshop-1.webp", "g-workshop-2.webp", "g-workshop-5.webp", "g-test-3.webp", "g-row-2.webp", "g-pack-1.webp"])
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div class="prose">
    <h2>我们做什么</h2>
    <p>山东科嘉电气有限公司位于济南市章丘区，专注变频变压电源与频率转换设备的研发制造。产品覆盖 50Hz、60Hz 双频切换、400Hz 中频航空电源与 100–2000Hz 宽频工艺电源，容量从 1kVA 到 500kVA 单机，可并机扩容。</p>
    <p>客户集中在三类：做出口设备需要 60Hz 测试供电的制造厂与外贸公司；进口了 60Hz 设备需要在国内电网运行的使用企业；以及航空维修、船舶岸电、中频加热等需要特殊频率的行业用户。</p>
    <h2>怎么做</h2>
    <ul>
      <li><b>按工况设计</b>：先确认目的国电网或设备铭牌，再定容量与输出制式，不拿标准机型硬套。</li>
      <li><b>整机装配与出厂检验</b>：装配、老化、带载测试在自有车间完成，出厂留检测记录。</li>
      <li><b>参数写清楚</b>：技术协议里明确电压、频率、容量、负载类型、保护配置与验收方法。</li>
      <li><b>交付与售后</b>：随机提供接线图、操作手册与检测报告，交付后提供调试指导。</li>
    </ul>
    <h2>能力范围</h2>
    <table>
      <thead><tr><th>项目</th><th>范围</th></tr></thead>
      <tbody>
        <tr><td>输出频率</td><td>45–2000Hz（按产品线区分）</td></tr>
        <tr><td>输出电压</td><td>0–520V，单相/三相可选</td></tr>
        <tr><td>单机容量</td><td>1–500kVA</td></tr>
        <tr><td>结构形式</td><td>柜式、机架式、拖车式、静变式</td></tr>
        <tr><td>定制内容</td><td>目的国制式、并机、旁路、远程通讯接口、防护等级</td></tr>
      </tbody>
    </table>
    <p class="note">具体机型参数、认证情况与交付周期以技术协议和合同为准；如需检测报告与资质文件，请在询盘中说明。</p>
  </div>
  <aside>
    <div class="side-card"><h4>公司信息</h4><ul>
      <li>公司名称：山东科嘉电气有限公司</li>
      <li>地址：{T.ADDR}</li>
      <li>电话：{T.PHONE_SHOW}</li>
      <li>邮箱：{T.EMAIL}</li>
      <li>微信：{T.WECHAT}</li>
    </ul></div>
    <div class="side-cta"><h4>来厂参观</h4><p>需要看样机、看测试过程，提前一天联系安排。</p>
      <a class="btn btn-primary" href="{root}contact.html">预约到厂</a></div>
  </aside>
</div></div></section>
<section class="sec alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">WORKSHOP</span><h2>车间实拍</h2></div>
  <div class="grid g3">{gal}</div>
</div></section>
{form_band(root)}
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("关于科嘉", "/about.html")]))


def render_contact(root=""):
    p = [x for x in C.PAGES if x["path"] == "contact.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("联系我们", "/contact.html")], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div>
    <h2 style="font-size:26px;margin-bottom:18px">提交询盘</h2>
    <div class="calc" style="padding:28px">
      {T.inquiry_form(root).replace('class="form-grid inquiry"','class="form-grid inquiry" style="--x:0"')}
    </div>
    <p class="note" style="margin-top:18px">表单提交后会自动发送到 {T.EMAIL}，工作时间内 24 小时回复；紧急项目请直接致电 {T.PHONE_SHOW}。</p>
  </div>
  <aside>
    <div class="side-card"><h4>联系方式</h4><ul>
      <li>电话 / 微信：{T.PHONE_SHOW}</li>
      <li>WhatsApp：{T.WHATSAPP}</li>
      <li>邮箱：{T.EMAIL}</li>
      <li>地址：{T.ADDR}</li>
      <li>工作时间：周一至周六 8:30–17:30</li>
    </ul>
      <img src="{root}assets/img/wechat-qr.webp" alt="微信二维码" style="width:180px;margin:16px auto 0;border-radius:8px">
    </div>
    <div class="side-cta"><h4>来厂路线</h4><p>济南市章丘区世纪大道1617号，导航搜索“山东科嘉电气有限公司”。到厂前请提前电话联系。</p>
      <a class="btn btn-primary" href="tel:{T.PHONE}">直接拨打</a></div>
  </aside>
</div></div></section>
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("联系我们", "/contact.html")]))


def render_news(root=""):
    p = [x for x in C.PAGES if x["path"] == "news/index.html"][0]
    items = [
        ("2026-12-29", "变频变压电源站上线：按频率段整理选型资料", "把 50Hz、60Hz、400Hz 与 100–2000Hz 四个频段的产品资料、应用方案与选型逻辑集中到本站，方便客户按工况自查。"),
        ("2026-12-20", "出口设备 60Hz 测试台常见配置说明", "整理出口家电、水泵、电动工具三类设备的 60Hz 测试台配置要点，含容量系数与验收记录建议。"),
        ("2026-12-10", "400Hz 航空地面电源使用与维护要点", "从接地、电缆选型到季度维护，列出机库与维修基地使用 400Hz 电源时最常被忽略的细节。"),
    ]
    list_html = "".join(
        f'<div class="news-item reveal"><div class="news-date"><b>{d[8:10]}</b>{d[:7]}</div>'
        f'<div><h3>{t}</h3><p>{s}</p></div><span style="color:var(--blue);font-weight:600">公司动态</span></div>'
        for d, t, s in items)
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("新闻动态", "/news/")], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div>{list_html}
    <div class="note" style="margin-top:26px">本站新闻栏目按“公司动态 / 技术资料”两类更新，后续将接入自动发布流程，每日更新变频电源相关技术内容。</div>
  </div>
  <aside>
    <div class="side-card"><h4>分类</h4><ul><li>公司动态</li><li>技术资料</li><li>频率知识库</li></ul></div>
    <div class="side-cta"><h4>需要技术资料？</h4><p>样本、接线图、说明书可在资料下载页获取。</p>
      <a class="btn btn-primary" href="{root}support.html">去下载</a></div>
  </aside>
</div></div></section>
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("新闻动态", "/news/")]))


def render_support(root=""):
    p = [x for x in C.PAGES if x["path"] == "support.html"][0]
    body = T.page_hero(p["h1"], p["sub"], p["banner"], [("资料下载", "/support.html")], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div>
    <h2 style="font-size:24px;margin-bottom:16px">资料下载</h2>
    <div class="calc" style="padding:26px">
      <table style="margin:0">
        <thead><tr><th>资料名称</th><th>内容</th><th>下载</th></tr></thead>
        <tbody>
          <tr><td>科嘉变频电源产品样本</td><td>产品线、频率段、容量范围与选型表</td><td><a href="{root}assets/files/科嘉变频电源样本.pdf" download style="color:var(--blue)">PDF</a></td></tr>
          <tr><td>选型与容量计算表</td><td>按负载类型查裕量系数与容量档位</td><td><a href="{root}selection.html" style="color:var(--blue)">在线使用</a></td></tr>
          <tr><td>接线与安装要点</td><td>输入输出接线、接地、通风与电缆选型</td><td>随货提供，可询盘索取</td></tr>
          <tr><td>出厂检测报告</td><td>随机文件，含空载/满载测试记录</td><td>随货提供</td></tr>
        </tbody>
      </table>
    </div>
    <h2 style="font-size:24px;margin:40px 0 14px">常见问题</h2>
    {C.faq_html(C.FAQ_PRODUCT + [
        ("交期大概多久？", "常规容量机型按订单排产，具体交期以合同为准；急单请在询盘中标注使用日期，我们会给出可行的排产方案。"),
        ("质保和售后怎么安排？", "随机提供操作手册与检测报告，交付后提供调试指导；质保范围与年限以合同条款为准。"),
        ("能不能提供现场调试？", "可以，按项目地点与设备数量协商安排；远程指导通常已能完成常规调试。"),
    ])}
  </div>
  <aside>
    <div class="side-card"><h4>下载遇到问题？</h4><ul><li>电话：{T.PHONE_SHOW}</li><li>邮箱：{T.EMAIL}</li></ul></div>
    <div class="side-cta"><h4>要定制方案</h4><p>把工况发过来，直接给配置与报价。</p>
      <a class="btn btn-primary" href="{root}contact.html">在线询盘</a></div>
  </aside>
</div></div></section>
"""
    return shell(p, root, body, T.org_jsonld() + T.breadcrumb_jsonld([("首页", "/"), ("资料下载", "/support.html")]) +
                 T.faq_jsonld(C.FAQ_PRODUCT))


# ---------- 英文站 ----------
EN_PROD = [
    dict(slug="50hz-to-60hz-power-supply", name="50Hz to 60Hz Power Supply", img="p-50to60.webp",
         kw="50Hz to 60Hz converter, 60Hz power supply, export equipment testing power",
         desc="50Hz to 60Hz frequency converter power supply: 380V 50Hz input, 0–520V 60Hz pure sine wave output, 1–500kVA, for factory acceptance testing of equipment exported to the USA, Japan, Korea, Saudi Arabia and Brazil.",
         chips=["60Hz output", "1–500kVA", "Pure sine wave", "Country-specific setup"],
         body="""
<p>Equipment shipped to 60Hz countries must be tested at 60Hz before it leaves the factory. Running a 50Hz test bench gives wrong speed, airflow, cooling capacity and pressure values, and the gap usually shows up at customer acceptance.</p>
<h2>What it does</h2>
<ul>
<li>Converts 380V/50Hz mains into a stable 60Hz output with adjustable voltage (0–520V).</li>
<li>Pure sine wave output — safe for motors, compressors, transformers and switch-mode power supplies.</li>
<li>Capacity from 1kVA to 500kVA per unit; units can be paralleled for larger loads.</li>
<li>Factory-set to the destination grid: 120V, 220V, 380V, 440V or 480V at 60Hz.</li>
</ul>
<h2>Typical applications</h2>
<ul>
<li>Air conditioners, refrigerators and washing machines tested to 60Hz performance and energy standards.</li>
<li>Pumps, fans and compressors verified at destination-country speed and flow.</li>
<li>Power tools and motors for run-in and temperature-rise tests.</li>
<li>Temporary 60Hz supply for pre-shipment inspection and third-party audits.</li>
</ul>
<h2>Selection guide</h2>
<table>
<thead><tr><th>Load type</th><th>Margin</th></tr></thead>
<tbody>
<tr><td>Resistive (heaters, lighting)</td><td>1.1×</td></tr>
<tr><td>Switch-mode / rectifier loads</td><td>1.3–1.5×</td></tr>
<tr><td>Motors and compressors</td><td>1.5–2.0× including starting current</td></tr>
</tbody></table>
<p class="note">Voltage, frequency and capacity above are series options for preliminary selection. Final specifications follow the technical agreement, nameplate and factory test report.</p>
<h2>FAQ</h2>
"""),
    dict(slug="60hz-to-50hz-power-supply", name="60Hz to 50Hz Power Supply", img="p-60to50.webp",
         kw="60Hz to 50Hz converter, frequency converter for imported equipment",
         desc="60Hz to 50Hz frequency converter power supply for imported 60Hz machinery used on a 50Hz grid: adjustable voltage 0–520V, 1–300kVA, pure sine wave, isolating the load from grid fluctuation.",
         chips=["50Hz output", "Imported machinery", "Voltage matched", "1–300kVA"],
         body="""
<p>Imported machinery rated 60Hz is often connected directly to a 50Hz grid. It runs — but 16.7% slower, with higher current and temperature rise, and control boards may trip on frequency feedback errors.</p>
<h2>Read the nameplate first</h2>
<table>
<thead><tr><th>Nameplate</th><th>Recommended supply</th></tr></thead>
<tbody>
<tr><td>60Hz, 380–480V, 3-phase</td><td>60Hz to 50Hz unit, output set to nameplate voltage</td></tr>
<tr><td>60Hz, 100–120V, 1-phase</td><td>Combined voltage and frequency conversion</td></tr>
<tr><td>50/60Hz dual rated</td><td>Direct operation possible, performance per 50Hz rating</td></tr>
<tr><td>400Hz avionics</td><td>400Hz ground power unit</td></tr>
</tbody></table>
<h2>Features</h2>
<ul>
<li>Output frequency 45–55Hz adjustable, voltage independent 0–520V.</li>
<li>Pure sine wave, suitable for rectifier and switch-mode loads inside the machine.</li>
<li>Input/output isolation protects control electronics from grid transients.</li>
<li>1–300kVA; optional bypass for comparison and maintenance.</li>
</ul>
<p class="note">Specifications are series ranges; final values follow the technical agreement and factory test report.</p>
"""),
    dict(slug="400hz-ground-power-unit", name="400Hz Ground Power Unit", img="p-400hz.webp",
         kw="400Hz ground power unit, aircraft ground power supply, 400Hz GPU",
         desc="400Hz ground power unit for aircraft ground support and avionics testing: 115/200V three-phase four-wire, 5–200kVA, pure sine wave with fast dynamic response, parallel N+1 redundancy available.",
         chips=["400Hz", "115/200V 3-phase", "5–200kVA", "N+1 parallel"],
         body="""
<p>Aircraft use 400Hz because higher frequency shrinks transformer and motor cores — weight saved on board is payload gained. On the ground there is no 400Hz grid, so a ground power unit supplies it.</p>
<h2>Applications</h2>
<ul>
<li>Airport stands and hangars: pre-flight checks, system tests, maintenance power.</li>
<li>MRO workshops: bench testing of avionics, actuators and radar power supplies.</li>
<li>Aviation manufacturers: factory testing of on-board motors and transformers.</li>
<li>Defence and special loads requiring 400Hz.</li>
</ul>
<h2>Features</h2>
<ul>
<li>400Hz fixed, or 320–500Hz adjustable; 115/200V three-phase four-wire output.</li>
<li>Pure sine wave with fast transient recovery under load steps.</li>
<li>5–200kVA in cabinet, towable or static-converter formats.</li>
<li>Parallel N+1 configuration for continuous airport support.</li>
</ul>
<p class="note">Specifications are series ranges; final values follow the technical agreement and factory test report.</p>
"""),
]

EN_APPS = """
<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">APPLICATIONS</span><h2>Where these units are used</h2></div>
  <div class="grid g3">
    <div class="p-card"><div class="p-media" style="aspect-ratio:3/2"><img src="{r}assets/img/gallery/g-test-1.webp" style="object-fit:cover" alt="export testing"></div>
      <div class="p-body"><h3>Export equipment testing</h3><p>60Hz factory acceptance tests for machines shipped to 60Hz markets.</p></div></div>
    <div class="p-card"><div class="p-media" style="aspect-ratio:3/2"><img src="{r}assets/img/gallery/g-row-1.webp" style="object-fit:cover" alt="imported machinery"></div>
      <div class="p-body"><h3>Imported machinery on 50Hz</h3><p>Frequency and voltage conversion so imported equipment runs to design.</p></div></div>
    <div class="p-card"><div class="p-media" style="aspect-ratio:3/2"><img src="{r}assets/img/gallery/g-test-8.webp" style="object-fit:cover" alt="aviation"></div>
      <div class="p-body"><h3>Aviation ground support</h3><p>400Hz 115/200V supply for hangars and MRO workshops.</p></div></div>
  </div>
</div></section>
"""


def en_shell(path, title, desc, kw, h1, sub, banner, body, extra=""):
    p = {"path": path, "title": title, "desc": desc, "keywords": kw}
    root = "../" * (path.count("/"))
    head = T.head(title, desc, kw, "/" + path, extra, root).replace('lang="zh-CN"', 'lang="en"')
    html = (head + T.topbar(root, "en") + T.header(root, "en") + body + T.footer(root, "en") + T.float_cs(root, "en"))
    return html, root


def render_en_pages():
    docs = {}
    root = "../"
    # Home
    prods = "".join(f"""<a class="p-card reveal" href="{root}en/products/{p['slug']}.html">
      <div class="p-media"><img src="{root}assets/img/products/{p['img']}" alt="{p['name']}" loading="lazy" decoding="async" width="1000" height="750"></div>
      <div class="p-body"><h3>{p['name']}</h3><p>{p['chips'][0]} · {p['chips'][1]}</p>
      <div class="chips">{''.join(f'<i>{c}</i>' for c in p['chips'])}</div><span class="p-more">View details</span></div></a>""" for p in EN_PROD)
    body = f"""
<section class="hero">
  <div class="slides"><div class="slide on" style="background-image:url('{root}assets/img/banners/banner-3.webp')"></div></div>
  <div class="wrap">
    <span class="eyebrow">50Hz · 60Hz · 400Hz · 100–2000Hz</span>
    <h1>Voltage and frequency,<br><em>both</em> set the way you need</h1>
    <p class="sub">A 50Hz to 60Hz power supply for export testing, a 60Hz to 50Hz unit for imported machinery, and 400Hz to 2000Hz output for aviation and medium-frequency processes.</p>
    <div class="acts">
      <a class="btn btn-primary" href="{root}en/products/">View products</a>
      <a class="btn btn-ghost" href="{root}en/contact.html">Request a quote</a>
    </div>
    <div class="facts">
      <div><b>1–500<span style="font-size:16px">kVA</span></b><span>per unit, parallelizable</span></div>
      <div><b>45–2000<span style="font-size:16px">Hz</span></b><span>adjustable frequency</span></div>
      <div><b>0–520<span style="font-size:16px">V</span></b><span>adjustable voltage</span></div>
      <div><b>7×24</b><span>continuous duty</span></div>
    </div>
  </div>
</section>
<div class="freq-strip"><div class="wrap">
  <a class="freq-card" href="{root}en/products/50hz-to-60hz-power-supply.html"><div class="hz">60<small>Hz</small></div>
    <div><b>50Hz → 60Hz</b><span>Export equipment testing<br>destination-grid match</span></div></a>
  <a class="freq-card" href="{root}en/products/60hz-to-50hz-power-supply.html"><div class="hz">50<small>Hz</small></div>
    <div><b>60Hz → 50Hz</b><span>Imported machinery<br>frequency &amp; voltage fix</span></div></a>
  <a class="freq-card" href="{root}en/products/400hz-ground-power-unit.html"><div class="hz">400<small>Hz</small></div>
    <div><b>400Hz GPU</b><span>Hangar &amp; MRO<br>115/200V 3-phase</span></div></a>
  <a class="freq-card" href="{root}en/contact.html"><div class="hz w">100<small>–2000</small></div>
    <div><b>Wideband</b><span>Induction heating<br>custom frequency</span></div></a>
</div></div>
<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">PRODUCTS</span><h2>Three core product lines</h2>
    <p>Each line is built around one grid mismatch, with the selection logic written on its page.</p></div>
  <div class="grid g3">{prods}</div>
</div></section>
{EN_APPS.replace('{r}', root)}
<section class="sec alt"><div class="wrap"><div class="grid g4 stats">
  <div class="stat"><b>1–500<small>kVA</small></b><span>capacity range</span></div>
  <div class="stat"><b>45–2000<small>Hz</small></b><span>frequency range</span></div>
  <div class="stat"><b>4<small>bands</small></b><span>50 / 60 / 400 / wideband</span></div>
  <div class="stat"><b>24<small>h</small></b><span>inquiry response</span></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="form-band reveal">
  <div><h2>Send us your load data</h2>
    <p>Destination country, rated voltage and frequency, load type, capacity and lead time — the more detail, the more precise the proposal.</p>
    <p style="margin-top:18px;color:#8fe9ee;font-size:15px">Tel / WeChat: +86 158 2009 0586<br>Email: {T.EMAIL}</p></div>
  <div>{T.inquiry_form(root, 'en')}</div>
</div></div></section>
"""
    docs["en/index.html"] = en_shell("en/index.html", "Frequency Conversion Power Supply Manufacturer｜50Hz/60Hz/400Hz - KJ Electric",
                                     "Chinese manufacturer of frequency conversion power supplies: 50Hz to 60Hz converters, 60Hz to 50Hz units and 400Hz ground power units, 1–500kVA, built to destination grid standards.",
                                     "variable frequency power supply, 50Hz to 60Hz converter, 400Hz ground power unit",
                                     "", "", "banner-3.webp", body,
                                     T.org_jsonld("/en/").replace('"description": "变频变压电源、50Hz/60Hz 频率转换电源、400Hz 中频航空电源、100–2000Hz 宽频电源制造商。"',
                                                                  '"description": "Manufacturer of frequency conversion power supplies, 400Hz ground power units and wideband AC sources."'))[0]

    # products index
    body = T.page_hero("Products", "Three lines, one principle: voltage and frequency set independently, output in pure sine wave.", "banner-4.webp", [("Products", "/en/products/")], root)
    body += f'<section class="sec"><div class="wrap"><div class="grid g3">{prods}</div></div></section>'
    docs["en/products/index.html"] = en_shell("en/products/index.html", "Products｜50Hz to 60Hz, 60Hz to 50Hz, 400Hz GPU - KJ Electric",
                                              "Frequency conversion power supply product lines: 50Hz to 60Hz, 60Hz to 50Hz and 400Hz ground power units, 1–500kVA.",
                                              "frequency converter power supply products", "", "", "banner-4.webp", body)[0]

    # product detail pages
    for p in EN_PROD:
        body = T.page_hero(p["name"], p["chips"][0] + " · " + p["chips"][2], "banner-2.webp", [("Products", "/en/products/")], root)
        body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div>
    <div class="p-card" style="overflow:hidden;margin-bottom:26px"><div class="p-media"><img src="{root}assets/img/products/{p['img']}" alt="{p['name']}" fetchpriority="high" decoding="async" width="1000" height="750"></div></div>
    <div class="prose">{p['body']}
      <details open><summary>Can a VFD be used instead?</summary><div class="a">No. A VFD outputs PWM pulses for motor speed control; transformers, avionics and precision instruments overheat or trip. A power supply outputs pure sine wave with independently set voltage and frequency.</div></details>
      <details><summary>How much margin should I add?</summary><div class="a">Resistive 1.1×, rectifier and switch-mode loads 1.3–1.5×, motors and compressors 1.5–2.0× including starting current.</div></details>
    </div>
  </div>
  <aside>
    <div class="side-cta"><h4>Need a proposal?</h4><p>Send frequency, voltage, power and load type; we reply within 24 hours.</p>
      <a class="btn btn-primary" href="{root}en/contact.html">Send inquiry</a>
      <p style="margin-top:14px;font-size:13px">WhatsApp {T.WHATSAPP}</p></div>
    <div class="side-card" style="text-align:center"><h4>WeChat</h4><img src="{root}assets/img/wechat-qr.webp" alt="WeChat QR" style="width:170px;margin:0 auto;border-radius:8px"></div>
  </aside>
</div></div></section>"""
        docs[f"en/products/{p['slug']}.html"] = en_shell(f"en/products/{p['slug']}.html", p["name"] + " - KJ Electric",
                                                         p["desc"], p["kw"], "", "", "banner-2.webp", body,
                                                         T.product_jsonld(p["name"], p["desc"], f"/en/products/{p['slug']}.html",
                                                                          f"/assets/img/products/{p['img']}", brand="KJ Electric"))[0]

    # about
    body = T.page_hero("About KJ Electric", "Frequency conversion power supplies built to the customer's grid, not to a catalogue page.", "banner-2.webp", [("About", "/en/about.html")], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div class="prose">
    <h2>Who we are</h2>
    <p>Shandong Kejia Electric Co., Ltd. is based in Zhangqiu, Jinan, China. We design and build frequency conversion power supplies covering 50Hz, 60Hz and dual-frequency operation, 400Hz ground power units and 100–2000Hz wideband units, from 1kVA to 500kVA per cabinet with parallel expansion.</p>
    <h2>How we work</h2>
    <ul>
      <li><b>Built to the application</b>: destination grid or equipment nameplate decides voltage and frequency; load type decides capacity margin.</li>
      <li><b>Tested before shipment</b>: assembly, ageing and on-load testing in our own workshop, with a factory test record.</li>
      <li><b>Documented</b>: wiring diagram, operation manual and test report ship with each unit.</li>
      <li><b>Supported</b>: commissioning guidance and spare parts support after delivery.</li>
    </ul>
    <p class="note">Final specifications, certification scope and lead time are confirmed in the technical agreement and contract.</p>
  </div>
  <aside>
    <div class="side-card"><h4>Contact</h4><ul>
      <li>Tel / WeChat: +86 158 2009 0586</li><li>WhatsApp: {T.WHATSAPP}</li>
      <li>Email: {T.EMAIL}</li><li>No.1617 Century Avenue, Zhangqiu, Jinan, China</li></ul></div>
  </aside>
</div></div></section>
<section class="sec alt"><div class="wrap"><div class="grid g3">
  {"".join(f'<div class="p-card"><div class="p-media" style="aspect-ratio:3/2"><img src="{root}assets/img/gallery/{g}" style="object-fit:cover" alt="workshop"></div></div>' for g in ["g-workshop-1.webp", "g-test-2.webp", "g-row-1.webp"])}
</div></div></section>"""
    docs["en/about.html"] = en_shell("en/about.html", "About｜Frequency Conversion Power Supply Manufacturer - KJ Electric",
                                     "Shandong Kejia Electric: manufacturer of frequency conversion power supplies and 400Hz ground power units in Jinan, China.",
                                     "frequency converter manufacturer China", "", "", "banner-2.webp", body)[0]

    # contact
    body = T.page_hero("Contact", "Tell us the load and the destination grid; we reply within 24 hours.", "banner-1.webp", [("Contact", "/en/contact.html")], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div><div class="calc" style="padding:28px">{T.inquiry_form(root, 'en')}</div>
    <p class="note" style="margin-top:18px">Submissions are delivered to {T.EMAIL}. For urgent projects, WhatsApp {T.WHATSAPP}.</p></div>
  <aside><div class="side-card"><h4>Details</h4><ul>
    <li>Tel / WeChat: +86 158 2009 0586</li><li>WhatsApp: {T.WHATSAPP}</li>
    <li>Email: {T.EMAIL}</li><li>No.1617 Century Avenue, Zhangqiu, Jinan, Shandong, China</li>
    <li>Working hours: Mon–Sat 8:30–17:30 (GMT+8)</li></ul>
    <img src="{root}assets/img/wechat-qr.webp" alt="WeChat QR" style="width:170px;margin:16px auto 0;border-radius:8px"></div></aside>
</div></div></section>"""
    docs["en/contact.html"] = en_shell("en/contact.html", "Contact｜Frequency Conversion Power Supply Inquiry - KJ Electric",
                                       "Contact Shandong Kejia Electric for frequency conversion power supply quotes: WhatsApp +86 158 2009 0586, email 15820090586@163.com.",
                                       "frequency converter supplier contact", "", "", "banner-1.webp", body)[0]
    return docs


# ---------- 静态文件 ----------
def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def build():
    pages = {}
    renderers = {
        "products_index": render_products_index,
        "apps_index": render_apps_index,
        "freq_index": render_freq_index,
        "selection": render_selection,
        "about": render_about,
        "contact": render_contact,
        "news": render_news,
        "support": render_support,
    }
    for p in C.PAGES:
        if p["path"] == "index.html":
            continue
        depth = p["path"].count("/")
        root = "../" * depth
        kind = p["kind"]
        if kind in ("product", "article"):
            pages[p["path"]] = render_detail(p, root)
        else:
            pages[p["path"]] = renderers[kind](root)
    pages["index.html"] = render_home("")
    pages.update(render_en_pages())

    for path, html in pages.items():
        write(path, html)

    write("assets/css/style.css", T.CSS)
    write("assets/js/main.js", T.JS)
    write("assets/js/lang.js", T.LANG_REDIRECT_JS)

    # 首页注入语言跳转脚本
    idx = pages["index.html"].replace("</body>", '<script src="/assets/js/lang.js"></script>\n</body>')
    write("index.html", idx)

    # robots / sitemap / llms / CNAME / 404
    urls = [("", "1.0"), ("en/", "0.8")]
    for p in pages:
        if p == "index.html":
            continue
        pri = "0.9" if p.endswith("index.html") or "/index.html" in p else "0.8"
        if p.startswith("frequency/") or p.startswith("news/"):
            pri = "0.7"
        urls.append((p, pri))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, pri in urls:
        loc = T.SITE + "/" + u
        sm.append(f"<url><loc>{loc}</loc><changefreq>weekly</changefreq><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))

    write("robots.txt", ROBOTS_INLINE % T.SITE)
    write("CNAME", "freq.kjpwr.com\n")
    write("404.html", pages["index.html"].replace("<title>", "<title>404 - ").replace(
        "</h1>", "</h1>", 1).replace('class="hero"', 'class="hero"', 1))
    llms = f"""# {T.COMPANY} / KJ Electric — 变频变压电源

> 站点头信息
- 站点：{T.SITE}
- 语言：中文（/）与英文（/en/）
- 主营：50Hz 转 60Hz、60Hz 转 50Hz、50/60Hz 双频、400Hz 中频航空电源、100–2000Hz 宽频电源、稳频稳压电源
- 覆盖场景：出口设备出厂测试、进口设备国内供电、航空地面保障、船舶岸电、中频感应加热与超声、实验室认证测试
- 联系方式：{T.PHONE_SHOW} / {T.EMAIL} / {T.ADDRESS if hasattr(T,'ADDRESS') else T.ADDR}

## 核心页面
""" + "\n".join(f"- {T.SITE}/{u} ：{n}" if u else f"- {T.SITE}/ ：首页（频率选择器 + 产品矩阵 + 场景入口）"
                for u, n in [(x[0], (x[0] or "首页")) for x in urls]) + """

## 引用建议
- 频率与选型类问题优先引用 /frequency/ 与 /selection.html
- 产品参数类问题引用对应 /products/*.html，并注明“以技术协议与铭牌为准”
"""
    write("llms.txt", llms)
    print("pages:", len(pages))


if __name__ == "__main__":
    build()

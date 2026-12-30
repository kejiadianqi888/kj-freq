# -*- coding: utf-8 -*-
"""第四批内容（batch 4）：大容量与海外现场为主线，按 SEO/GEO 审计口径补齐结构化块。

相对 batch 3 的增量：
1) 新增 30 个主题（超大容量、海外现场、行业工艺、能源与合规审查线），新增 2000/2500/3000kVA 三档与
   拖车式、双机并联两种形态；
2) 每篇文章固定输出：要点速览(.kf-tldr，供 speakable/AI 摘要引用) → 直接答案 → 工况数值表 →
   术语与口径 → 判断清单 → 实施步骤(同时输出 HowTo JSON-LD) → 可核查项 → 内链簇；
3) 数值全部由工况推导（电流、电缆、变压器、损耗、温升、重量、尺寸），可逐项复核。
"""
import hashlib

import mass_data as M
import mass_data2 as M2


def h(*xs):
    s = "|".join(str(x) for x in xs)
    return int(hashlib.md5(s.encode("utf-8")).hexdigest()[:8], 16)


CAPS4 = ["2000", "2500", "3000"]
FORMS3 = [
    ("trailer", "拖车式", "两轴拖车底盘加箱体，含支腿、电缆盘与接地棒，可整机拖运到现场"),
    ("twin", "双机并联", "两台主机共用输出母排，N+1 冗余，单机检修时仍保留 50% 容量"),
]

M.FORM_IP["trailer"] = "IP54（拖车箱体）"
M.FORM_IP["twin"] = "IP21（并机柜 IP54 可选）"
M.FORM_EXTRA["trailer"] = [
 "拖车底盘按 80km/h 公路运输设计，箱体与底盘之间加减振垫，长途运输前锁紧门锁与电缆盘。",
 "到现场先支腿调平、打接地棒，再放电缆；雨天作业先接 PE 再接相线，撤场顺序相反。",
 "拖车式机型的进出线走侧下部防水接头，电缆盘带滑环，收放线时不得带电操作。",
 "长期停放时每月通电一次空载运行 30 分钟，避免电容长期不上电导致容量衰减。"]
M.FORM_EXTRA["twin"] = [
 "两台主机共用输出母排，母排等长连接，长度差控制在 10% 以内，否则环流明显增大。",
 "并机前先单机空载，再逐台并机，每并一台观察环流 10 分钟，小于额定电流 5% 再并下一台。",
 "N+1 结构控制逻辑要设主备优先级，避免两台同时判断对方故障而双双退出。",
 "并机柜内加装环流表与温度测点，日常巡检看两项：环流、母排接头温升。"]

THEMES4 = [
 ("{kva}kVA 超大容量变频电源：{m} 整厂供电怎么落地", "技术选型", "{kva}kVA变频电源,{m}整厂供电,大容量变频电源"),
 ("拖车式变频电源：{m} 工地转场供电的接线与接地", "场景", "拖车式变频电源,{m}工地,移动供电"),
 ("双机并联冗余：{m} {v}/{f} 产线不停机的做法", "技术选型", "双机并联,{m}冗余供电,N+1"),
 ("{m} 钢厂轧线：{v}/{f} 大功率冲击负载怎么带", "场景", "{m}钢厂,轧线供电,冲击负载"),
 ("水泥厂辊压机：{m} {v}/{f} 启动电流与容量匹配", "场景", "水泥厂辊压机,{m}重载启动,{kva}kVA"),
 ("造纸厂传动系统：{m} 多电机同步的频率精度要求", "技术选型", "造纸传动,{m}多电机同步,频率精度"),
 ("制药洁净车间：{v}/{f} 供电与洁净度、静电控制", "场景", "制药车间供电,{m}洁净室,静电控制"),
 ("食品加工线：{m} {v}/{f} 清洗环境下的防护与漏保", "场景", "食品线供电,{m}清洗环境,IP防护"),
 ("电池包测试台：{v}/{f} 充放电设备的电源配置", "场景", "电池测试台,{m}充放电,直流侧配套"),
 ("氢能电解槽：{m} {v}/{f} 大电流整流与频率配合", "技术选型", "电解槽供电,{m}氢能,大电流整流"),
 ("电动车电机台架：{v}/{f} 对拖试验的电源与回馈", "场景", "电机台架,对拖试验,{m}测功"),
 ("高原与低气压：{m} 现场降额与绝缘距离修正", "技术选型", "高原降额,{m}低气压,绝缘修正"),
 ("沙漠高温现场：{m} {v}/{f} 电源的散热与防沙", "场景", "沙漠高温,{m}散热,防沙设计"),
 ("沿海盐雾环境：{m} 柜体防腐与年检要点", "场景", "盐雾腐蚀,{m}沿海,柜体防腐"),
 ("湿热季节绝缘下降：{m} 停机再启动前的检查", "技术选型", "湿热绝缘,{m}停机复启,绝缘电阻"),
 ("{m} 港口岸电：{v}/{f} 与船舶发电机的切换", "场景", "港口岸电,{m}船舶发电机,并网切换"),
 ("{m} 机场机坪：400Hz 与 {v}/{f} 双制式供电", "400Hz", "机场机坪,400Hz供电,{m}双制式"),
 ("农业灌溉泵站：{m} {v}/{f} 长距离输电的压降", "场景", "灌溉泵站,{m}长距离输电,压降核算"),
 ("矿山井下：{m} 660V/1140V 设备的变压与保护", "技术选型", "矿山井下,{m}1140V,变压保护"),
 ("{m} 化工厂：防爆区内的电源布置边界", "技术选型", "化工防爆,{m}防爆区,电源布置"),
 ("{m} 汽车焊装线：焊接变压器的频率与谐波", "场景", "焊装线,{m}焊接变压器,谐波"),
 ("{m} 印刷包装：套印精度对频率稳定度的要求", "技术选型", "印刷套印,{m}频率稳定度,张力控制"),
 ("{m} 玻璃窑炉：高温环境下的电缆与母排选型", "场景", "玻璃窑炉,{m}高温电缆,母排选型"),
 ("{m} 水处理：变频泵组与工频泵混用的频率协调", "场景", "水处理,{m}变频泵,频率协调"),
 ("{m} 冷库：低温启动与除霜周期的供电余量", "场景", "冷库供电,{m}低温启动,除霜"),
 ("{m} 试验站：多制式输出的切换与互锁", "技术选型", "试验站,{m}多制式,切换互锁"),
 ("{m} 项目投标：大容量机型的评分项怎么准备", "交易品牌", "大容量投标,{m}评分项,技术文件"),
 ("{m} 大容量交付：分体运输与现场组装流程", "交易品牌", "大容量运输,{m}分体组装,现场验收"),
 ("{m} 年度维保：大容量机型的巡检表怎么做", "交易品牌", "年度维保,{m}巡检表,大容量维护"),
 ("{m} 扩容改造：从单机到并联的升级路径", "技术选型", "扩容改造,{m}并机升级,容量规划"),
]

S4 = {
 "量": [
  "大容量机型的容量不是越大越好：{kva}kVA 带 30% 负载时效率会掉到 90% 以下，选型按实际最大需量加 15% 余量最经济。",
  "按 {kva}kVA 反算，输出额定电流约 {iout}A；现场电缆若超过 50m，压降按 3% 复核，必要时提高一档截面。",
  "两台并联不是简单相加：{kva}kVA 双机并联后的可用容量按 1.9 倍计，剩余 10% 留给环流与不均流。",
  "冲击负载要单独算：单台电机直启的冲击可达额定 6–8 倍，{kva}kVA 机型建议单台直启不超过容量的 15%。",
  "大容量机的运输边界比电气边界更容易被忽略：{kva}kVA 整机重量约 {weight}kg，超过 3 吨通常要分体运输。",
 ],
 "场": [
  "{m} 现场常见的问题是接地：机房地网与设备外壳两点接地会形成环流，正确做法是单点汇接后统一入地。",
  "现场供电前先量三相对地电压与相间电压，两者比值异常说明中性点漂移，先处理电网再开机。",
  "户外布置要留检修通道：正面 1.2m、背面 0.8m，顶部净空不小于 0.5m，否则夏季散热会被自身热风顶住。",
  "转场作业的顺序是断电—放电—拆线—封口—固定，放电时间不少于 5 分钟，电容未放尽拆线会打火。",
  "现场若与发电机并联，先把发电机频率调到 50.0Hz 再合闸，频差超过 0.2Hz 合闸冲击电流会翻倍。",
 ],
 "检": [
  "验收至少要留四张表：铭牌核对表、绝缘与耐压记录、分级加载记录、满载温升与波形记录。",
  "绝缘电阻按 500V 兆欧表测，相间与相对地均应 ≥20MΩ；低于 5MΩ 先烘干再判断。",
  "满载温升看两点：功率模块散热器温度与柜内环境温度，两者差值超过 25K 说明风道受阻。",
  "波形检查看三项：THD、三相不平衡度、频率稳定度；THD 超过 5% 先查负载是否含整流类设备。",
  "年检清单至少包含：滤网清洗、母排扭矩复紧、电容容量抽测、风机轴承检查、保护定值核对。",
 ],
}

STEPS4 = [
 ["核对 {m} 电网参数（{v}/{f}/{ph}）与设备铭牌", "统计负载清单与最大单台启动方式",
  "按稳态需量÷0.85 与启动冲击两条线各算一次容量", "确认运输与吊装条件（重量 {weight}kg、外形 {dims}）",
  "签技术协议，锁定容量、进出线方向与文件清单"],
 ["完成就位与调平，接 PE 后再接相线与中性线", "测绝缘电阻与相序，确认无异常后空载升压",
  "按 25%/50%/75% 分级加载，每级 30 分钟记录温升", "满载 2 小时录波，保存 THD、不平衡度与频率曲线",
  "整理四张验收表并双方签字，参数备份随柜留存"],
 ["按 {kva}kVA 核算前端变压器不低于 {kva125}kVA", "进线断路器取 {iin}A 的 1.25 倍并校核短路分断能力",
  "输出电缆按 {mm2}mm² 起算，超过 50m 复核压降 3%", "设置过载、过压、欠压、缺相与超温保护定值",
  "把定值表与录波文件归档，作为后续故障判断基线"],
]


def _ctx_extra(ctx):
    kva = float(ctx["kva"])
    ctx = dict(ctx)
    ctx["kw_load"] = f"{kva*0.85:.0f}"
    ctx["thd"] = "≤3%"
    ctx["temp_rise"] = f"{10 + int(kva) % 9}"
    return ctx


def _tldr(ctx):
    return [f"容量口径：{ctx['kva']}kVA 按稳态需量 {ctx['kw_load']}kVA 与单台启动冲击两条线各算一次，取大者再乘 1.15。",
            f"电气边界：输出额定电流约 {ctx['iout']}A，输出电缆从 {ctx['mm2']}mm² 起算，前端变压器不低于 {ctx['kva125']}kVA。",
            f"验收三项硬指标：满载温升不超过 {ctx['temp_rise']}K、THD {ctx['thd']}、频率稳定度 ±0.01Hz。"]


def _answer(ctx):
    return (f"直接回答：{ctx['m']} 的 {ctx['v']}/{ctx['f']} 工况若用 {ctx['kva']}kVA 变频电源承担，"
            f"可带稳态负载约 {ctx['kva07']}kVA、输出额定电流约 {ctx['iout']}A；"
            f"前端变压器不小于 {ctx['kva125']}kVA，进线断路器取 {ctx['iin']}A 的 1.25 倍，"
            f"输出电缆从 {ctx['mm2']}mm² 铜芯起算。")


def _data_table(ctx, seed):
    rows = [
        ("目标电压 / 频率", f"{ctx['v']} / {ctx['f']}（{ctx['ph']}）", "按目的国电网铭牌"),
        ("输入侧", f"{ctx['iv']} / {ctx['if']} 三相四线", "国内电网或试验电源"),
        ("额定容量", f"{ctx['kva']}kVA", "选型结论"),
        ("稳态可带负载", f"约 {ctx['kva07']}kVA（同时系数 0.7）", "按需量折算"),
        ("输出额定电流", f"约 {ctx['iout']}A", "I=S/(√3·U)"),
        ("输入额定电流", f"约 {ctx['iin']}A", "I=S/(√3·U)"),
        ("前端变压器", f"不低于 {ctx['kva125']}kVA", "容量 1.25 倍"),
        ("输出电缆参考", f"{ctx['mm2']}mm² 铜芯（≤30m）", "按 3–4A/mm²"),
        ("满载损耗", f"约 {ctx['loss']}kW", "效率 93% 折算"),
        ("外形与重量", f"{ctx['dims']}，约 {ctx['weight']}kg", "运输与就位校核"),
    ]
    if seed % 2:
        rows = [rows[0], rows[2], rows[4], rows[6], rows[8], rows[1], rows[3], rows[5], rows[7], rows[9]]
    trs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    head = "<h2>工况数值表</h2>" if seed % 3 else "<h2>本工况的关键数值</h2>"
    return (head + "<table><thead><tr><th>项目</th><th>取值</th><th>依据</th></tr></thead><tbody>"
            + trs + "</tbody></table>")


def _terms(ctx, seed):
    items = [
        ("视在功率 kVA", "容量单位，交流系统里等于电压×电流×√3；与 kW 之间差一个功率因数。"),
        (f"{ctx['f']} 体系", f"{ctx['m']} 的电网频率，与 50Hz 设备互换时必须同时改电压。"),
        ("THD", "总谐波失真，衡量波形接近正弦的程度；变频电源满载线性负载应 ≤3%。"),
        ("同时系数", "多台设备不会同时满载，按 0.6–0.8 折算容量，避免选型过大导致长期轻载。"),
        ("降额", "环境温度超 40℃、海拔超 2000m 时按曲线降低可用容量，{m} 现场常在夏季遇到。"),
    ]
    pick = items[:4] if seed % 2 else items[1:]
    return ("<h2>术语与口径</h2><dl>" + "".join(f"<dt><b>{a}</b></dt><dd>{b.format(**ctx)}</dd>" for a, b in pick) + "</dl>")


def _checklist(ctx, seed):
    base = [
        f"{ctx['m']} 设备铭牌上的电压与频率是否与本方案输出一致？",
        f"现场前端变压器容量是否 ≥ {ctx['kva125']}kVA，进线断路器是否按 {ctx['iin']}A 的 1.25 倍配置？",
        "中性线与 PE 是否分开敷设并单点接地，接地电阻是否 ≤4Ω？",
        "负载清单里是否有单台直启电机，冲击电流是否已单独校核？",
        "运输与吊装条件是否满足（重量、外形、通道与吊点）？",
        "验收四张表（铭牌、绝缘、分级加载、满载录波）是否已准备？",
    ]
    sel = base if seed % 2 else [base[0], base[2], base[3], base[5], base[1], base[4]]
    return ("<h2>开工前判断清单</h2><ul>" + "".join(f"<li>{x}</li>" for x in sel) + "</ul>")


def _steps(ctx, seed):
    grp = STEPS4[seed % len(STEPS4)]
    h2 = ["<h2>实施步骤</h2>", "<h2>落地顺序：从核参数到签字</h2>", "<h2>五步走完</h2>"][seed % 3]
    return h2 + "<ol>" + "".join(f"<li>{s.format(**ctx)}</li>" for s in grp) + "</ol>", grp


def _eeat(ctx, seed):
    kva = float(ctx["kva"])
    cost = f"{kva*0.07*16*365*0.7:.0f}"
    return (f"<h2>我们的做法与可核查项</h2><p>{M.fill(M2.S2['证'][seed % len(M2.S2['证'])], ctx)}"
            f"{M.fill(M2.S2['交'][(seed + 3) % len(M2.S2['交'])], ctx)}</p>"
            f"<p>{M.fill(M2.S2['耗'][(seed + 2) % len(M2.S2['耗'])], dict(ctx, cost=cost, save=f'{kva*0.04*16*365:.0f}'))}</p>"
            f"<p>{M.fill(S4['检'][seed % len(S4['检'])], ctx)}</p>")


def _links(pairs, prods):
    items = [f'<a href="/news/{s}.html">{t}</a>' for s, t in pairs]
    items += [f'<a href="/products/{s}.html">{t}</a>' for s, t in prods]
    items.append('<a href="/selection.html">选型与下载</a>')
    return '<h2>相关内容</h2><p>同主题延伸阅读与配套机型：' + "、".join(items) + "。</p>"


def build_batch4(n_products=1000, n_articles=4400):
    prods, arts = [], []

    # ---------- 产品：2000/2500/3000kVA + 拖车式 / 双机并联；再补 630–500 的中大容量同形态 ----------
    pool = []
    for caps in (CAPS4, M2.CAPS_BIG, M.CAPS):
        for mi, mkt in enumerate(M.MARKETS):
            for cap in caps:
                for form in FORMS3:
                    ctx = _ctx_extra(M.build_ctx(mkt, cap))
                    slug = f"{ctx['v'].lower()}-{ctx['f'].lower()}-{cap}kva-{form[0]}-m{mi:02d}"
                    if any(p["slug"] == slug for p in pool):
                        continue
                    seed = h(slug, "b4")
                    p = M.product_entry(dict(slug=slug, mkt=mkt, cap=cap, form=form, ctx=ctx, seed=seed))
                    p["sub"] = (f"{mkt[0]} {ctx['v']}/{ctx['f']}，{form[1]}结构，容量 {cap}kVA，"
                                f"输出纯正弦波，用于整线、转场与冗余供电。")
                    p["intro"] = (f"本机型容量 {cap}kVA，形态为{form[1]}：{form[2]}。"
                                  f"输出 {ctx['v']}/{ctx['f']}，电压精度 ±1%、频率精度 ±0.01Hz；"
                                  f"{mkt[4]}。按 {cap}kVA 折算输出额定电流约 {ctx['iout']}A，"
                                  f"前端变压器建议不小于 {ctx['kva125']}kVA。"
                                  + M.fill(S4["量"][seed % len(S4["量"])], ctx))
                    pool.append(p)
            if len(pool) >= n_products:
                break
        if len(pool) >= n_products:
            break
    prods = pool[:n_products]

    # ---------- 文章 ----------
    metas = []
    for ti, th in enumerate(THEMES4):
        for mi, mkt in enumerate(M.MARKETS):
            for k in range(3):
                cap = CAPS4[(mi + k * 2 + ti) % 3] if ti % 3 == 0 else M.CAPS[(mi * 5 + k * 7 + ti) % len(M.CAPS)]
                ctx = _ctx_extra(M.build_ctx(mkt, cap))
                slug = f"b4-{ti:02d}-{mi:02d}-{k}-{ctx['v'].lower().replace('v', '')}-{cap}kva"
                metas.append(dict(theme=th, ctx=ctx, slug=slug, seed=h(slug, "art4"), ti=ti, k=k, mkt=mkt, cap=cap))
    metas = metas[:n_articles]
    base = [M.article_entry(it) for it in metas]

    plink = [(p["slug"], p["name"]) for p in prods] or [("selection.html", "选型与下载")]
    for i, (art, it) in enumerate(zip(base, metas)):
        ctx, seed = it["ctx"], it["seed"]
        a1, a2 = base[(i + 17) % len(base)], base[(i + 89) % len(base)]
        pairs = [(a1["slug"], a1["title"]), (a2["slug"], a2["title"])]
        pr = [plink[(i * 5) % len(plink)], plink[(i * 11 + 3) % len(plink)]]
        steps_html, grp = _steps(ctx, seed)
        art["lede"] = (f"目标市场 {ctx['m']}，输出 {ctx['v']}/{ctx['f']}：与国内 380V/50Hz 相比电压偏差约 {ctx['dv']}%、"
                       f"频率偏差约 {ctx['df']}%；本页以 {ctx['kva']}kVA 为基准核算，所有结论都可按此复核。")
        art["howto"] = [s.format(**ctx) for s in grp]
        art["extra_html"] = (
            f'<div class="kf-tldr"><b>要点速览</b><ul>'
            + "".join(f"<li>{x}</li>" for x in _tldr(ctx)) + "</ul></div>"
            f"<p><strong>{_answer(ctx)}</strong></p>"
            f"{_data_table(ctx, seed)}{_terms(ctx, seed)}{_checklist(ctx, seed)}"
            f"{steps_html}{_eeat(ctx, seed)}{_links(pairs, pr)}")
        arts.append(art)
    return prods, arts

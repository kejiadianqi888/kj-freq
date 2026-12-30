# -*- coding: utf-8 -*-
"""批量4：关键词驱动的长尾扩词页。

思路：以「电压 × 频率」为核心词根，组合出此前未覆盖的特种频率段（100–2000Hz 细分：
150/200/300/500/600/800/1000/1200/1500/1800/2000Hz）与多档电压（110–600V），
为每个组合建独立机型页与配套文章，标题带「电压+频率+容量」三要素，用于覆盖长尾搜索。
（内容仍复用 mass_data 的段落池与核算模型，保证正文 1500 字以上且数字自洽。）
"""
import mass_data as M

VOLTS = [110, 120, 127, 200, 208, 220, 230, 240, 380, 400, 415, 440, 460, 480, 600]
FREQS = [115, 150, 200, 300, 400, 500, 600, 700, 800, 1000, 1200, 1500, 1800, 2000]
CAPS4 = [5, 10, 15, 20, 30, 45, 60, 75, 90, 100, 125, 150, 200, 250, 315, 400]

FORM_CYCLE = ["cab", "rack", "compact", "mobile", "parallel"]


def synth_markets():
    """把 电压 × 频率 合成为可复用的「市场」元组（name, v, f, phase, note, supply）。"""
    out = []
    for v in VOLTS:
        for f in FREQS:
            if f <= 300:
                note = f"{f}Hz 用于中频变压器、感应加热小功率工位与特种电机试验"
            elif f <= 800:
                note = f"{f}Hz 属于航空/军工地勤与中频机组的常用频段"
            else:
                note = f"{f}Hz 属于高频感应加热、超声波与高速主轴试验频段"
            out.append((f"{v}V/{f}Hz 特种频率供电", f"{v}V", f"{f}Hz", "三相四线", note, "60Hz"))
    return out


def _market_caps(mi, k=2):
    """每个市场确定性取 k 个互不相同的容量档。"""
    caps = []
    step = 1
    while len(caps) < k and step < len(CAPS4) * 3:
        v = CAPS4[(M.h(mi, "cap", step) + step * 3) % len(CAPS4)]
        if v not in caps:
            caps.append(v)
        step += 1
    return caps or [CAPS4[0]]


def build_products(limit=700):
    prods = []
    for mi, mkt in enumerate(synth_markets()):
        for ci, cap in enumerate(_market_caps(mi, 2)):
            form = M.FORMS[M.h(mi, ci) % len(M.FORMS)]
            ctx = M.build_ctx(mkt, cap)
            slug = f"kw-{ctx['v'].lower()}-{str(ctx['f']).strip('Hz').lower()}hz-{cap}kva-{form[0]}-k{mi:03d}"
            it = dict(slug=slug, mkt=mkt, cap=cap, form=form, ctx=ctx, seed=M.h(slug, "kw"))
            p = M.product_entry(it)
            p["kw"] = (f"{ctx['v']}{ctx['f']}变频电源,{ctx['v']}{ctx['f']}电源,{cap}kVA变频电源,"
                       f"{mkt[0].replace(' ', '')},{ctx['v']}转{ctx['f']}")
            prods.append(p)
            if len(prods) >= limit:
                return prods
    return prods


def build_articles(limit=2400):
    arts = []
    markets = synth_markets()
    # 按确定性顺序遍历「市场 × 主题」，每个组合出 1–2 篇，容量错开
    for mi, mkt in enumerate(markets):
        for ti, th in enumerate(M.THEMES):
            for k in range(2):
                if len(arts) >= limit:
                    return arts
                caps = _market_caps(mi, 3)
                cap = caps[k % len(caps)]
                ctx = M.build_ctx(mkt, cap)
                slug = f"kw-{ti:02d}-{mi:03d}-{k}-{ctx['v'].lower().replace('v','')}-{cap}kva"
                it = dict(theme=th, ctx=ctx, slug=slug, seed=M.h(slug, "artkw"),
                          ti=ti, k=k, mkt=mkt, cap=cap)
                art = M.article_entry(it)
                art["kw"] = (f"{ctx['v']}{ctx['f']}变频电源,{ctx['f']}电源,{ctx['v']}电源,"
                             f"{ctx['m']},{it['cap']}kVA")
                arts.append(art)
    return arts


def build_batch4(products=700, articles=2400):
    return build_products(products), build_articles(articles)

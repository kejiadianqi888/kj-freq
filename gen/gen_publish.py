# -*- coding: utf-8 -*-
"""扩词表 → 产品页 + 文章页 + 栏目页 + sitemap 分片 + llms 更新。
运行：python3 gen_publish.py
产物写入 ../site（与 build.py 的产物合并，不覆盖原有页面）。
"""
ROBOTS_INLINE = "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\nUser-agent: OAI-SearchBot\nAllow: /\nUser-agent: ChatGPT-User\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\nUser-agent: Applebot-Extended\nAllow: /\nUser-agent: Amazonbot\nAllow: /\nUser-agent: meta-externalagent\nAllow: /\nUser-agent: CCBot\nAllow: /\n\nSitemap: %s/sitemap.xml\n"
import os, re, json, hashlib, datetime
import tpl as T
import build as B
import pub_products as PP
import pub_articles_1 as A1
import pub_articles_2 as A2
import pub_articles_3 as A3
import pub_articles_en as AE
import pub_products_2 as PP2
import pub_articles_4 as A4
import pub_articles_5 as A5
import pub_articles_en_2 as AE2
import mass_data as MD
import mass_data2 as MD2
import kw_expand as KE4
import kw10k as K10
_MP, _MA = MD.build_mass(int(os.environ.get("MASS_PAGES", "15000")))
_MP3, _MA3 = MD2.build_batch3(int(os.environ.get("MASS3_PRODUCTS", "1000")),
                              int(os.environ.get("MASS3_ARTICLES", "4000")))
_MP4, _MA4 = KE4.build_batch4(int(os.environ.get("MASS4_PRODUCTS", "500")),
                              int(os.environ.get("MASS4_ARTICLES", "1200")))

OUT = os.environ.get("SITE_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
TODAY = datetime.date.today().isoformat()

_MP5, _MA5 = K10.build(int(os.environ.get("K10_ARTICLES", "10000")))
ARTS_ZH = A1.ART + A2.ART + A3.ART + A4.ART + A5.ART + _MA + _MA3 + _MA4 + _MA5
ARTS_EN = AE.ART + AE2.ART
PRODUCTS = PP.PRODUCTS + PP2.PRODUCTS + _MP + _MP3 + _MP4



LINK_FIX = {
    "/products/": "/products/index.html",
    "/products/50hz-to-60hz/": "/products/50hz-to-60hz.html",
    "/products/60hz-to-50hz/": "/products/60hz-to-50hz.html",
    "/products/50-60hz-dual/": "/products/50-60hz-dual.html",
    "/products/400hz/": "/products/400hz.html",
    "/products/100-2000hz/": "/products/100-2000hz.html",
    "/products/cvcf/": "/products/cvcf.html",
    "/applications/export-testing/": "/applications/export-testing.html",
    "/applications/import-equipment/": "/applications/import-equipment.html",
    "/applications/aviation-400hz/": "/applications/aviation-400hz.html",
    "/applications/marine-shore-power/": "/applications/marine-shore-power.html",
    "/applications/induction-heating/": "/applications/induction-heating.html",
    "/frequency/50hz-vs-60hz/": "/frequency/50hz-vs-60hz.html",
    "/frequency/60hz-equipment-on-50hz/": "/frequency/60hz-equipment-on-50hz.html",
    "/frequency/400hz-basics/": "/frequency/400hz-basics.html",
    "/frequency/vfd-vs-vfp/": "/frequency/vfd-vs-vfp.html",
    "/selection/": "/selection.html", "/support/": "/support.html",
    "/about/": "/about.html", "/contact/": "/contact.html",
}


def fix_link(u):
    if u in LINK_FIX:
        return LINK_FIX[u]
    if u.endswith("/") and u != "/":
        cand = u.rstrip("/") + ".html"
        if os.path.exists(os.path.join(OUT, cand.lstrip("/"))):
            return cand
        if os.path.exists(os.path.join(OUT, cand.lstrip("/"), "index.html")):
            return u
    return u


def h(s, n=0):
    """确定性哈希，用于变体选择。"""
    v = int(hashlib.md5((s + str(n)).encode()).hexdigest()[:8], 16)
    return v


def pick(seq, seed, offset=0):
    return seq[(h(seed) + offset) % len(seq)]


# ---------------- 文案积木 ----------------
CAT_NAME = {
    "50→60Hz": "50Hz 转 60Hz 出口",
    "60→50Hz": "60Hz 转 50Hz 进口",
    "400Hz": "400Hz 中频航空",
    "100–2000Hz": "100–2000Hz 宽频与特种频率",
    "场景": "应用场景与方案",
    "技术选型": "技术选型与安装",
    "交易品牌": "采购与品牌",
    "频率知识": "频率知识",
    "English": "English",
}

GRID_TABLE = """
<h2>目的国电网对照：先对表，再选型</h2>
<table>
<thead><tr><th>国家 / 地区</th><th>常见电压</th><th>频率</th><th>选型提示</th></tr></thead>
<tbody>
<tr><td>美国</td><td>480 / 208 / 240 / 120V</td><td>60Hz</td><td>工业三相 480V，单相 120V，需三相四线与独立接地</td></tr>
<tr><td>加拿大</td><td>600 / 480 / 208V</td><td>60Hz</td><td>600V 属高降压比，绝缘距离按高压校核</td></tr>
<tr><td>日本</td><td>100 / 200V</td><td>关东 50Hz / 关西 60Hz</td><td>双制式，需双频机；三相多为三线制</td></tr>
<tr><td>韩国</td><td>220 / 380V</td><td>60Hz</td><td>与国内电压相近，只做变频</td></tr>
<tr><td>沙特 / 阿联酋</td><td>127 / 220 / 380 / 440V</td><td>60Hz</td><td>高温环境，容量按 45℃ 降额</td></tr>
<tr><td>巴西</td><td>127 / 220 / 380V</td><td>60Hz</td><td>单相 127V、三相 220V，需双压输出</td></tr>
<tr><td>菲律宾</td><td>220V</td><td>60Hz</td><td>与国内同压，只做变频</td></tr>
<tr><td>中国 / 欧盟</td><td>220 / 380 / 400V</td><td>50Hz</td><td>进口设备回流后需降频</td></tr>
</tbody></table>
"""

IMPORT_TABLE = """
<h2>进口设备频率敏感度对照</h2>
<table>
<thead><tr><th>设备部位</th><th>对 50Hz 的敏感度</th><th>处理方式</th></tr></thead>
<tbody>
<tr><td>工频异步电机（泵、风机、压缩机）</td><td>高：转速降 16.7%，出力按三次方下降</td><td>必须变频供电或更换电机</td></tr>
<tr><td>工频变压器、电抗器</td><td>高：磁通上升 20%，可能饱和过热</td><td>降额使用或变频供电</td></tr>
<tr><td>变频器驱动的电机</td><td>低：输入多为 47–63Hz 宽频</td><td>可直接接市电</td></tr>
<tr><td>开关电源、控制回路</td><td>低：85–264V 宽压输入</td><td>可直接接市电</td></tr>
<tr><td>电网频率计时 / 计数电路</td><td>高：走时慢 16.7%</td><td>单独变频或改用晶振时钟</td></tr>
<tr><td>伺服、主轴驱动器</td><td>中：宽频但受纹波影响</td><td>加隔离变压器与稳压</td></tr>
</tbody></table>
"""

HZ400_TABLE = """
<h2>400Hz 供电关键参数</h2>
<table>
<thead><tr><th>参数</th><th>常见要求</th><th>说明</th></tr></thead>
<tbody>
<tr><td>输出电压</td><td>115V 相电压 / 200V 线电压</td><td>三相四线星形，军用另有 270V 直流</td></tr>
<tr><td>频率</td><td>400Hz ±0.5%（±2Hz）</td><td>长时测试要求漂移 ≤0.1%</td></tr>
<tr><td>电压总谐波畸变</td><td>THD ≤3%，精密测试 ≤1.5%</td><td>超限会导致航电模块报故障</td></tr>
<tr><td>三相不平衡度</td><td>≤2%</td><td>不平衡会引起电机负序发热</td></tr>
<tr><td>瞬态恢复</td><td>50% 负载跳变 ≤20ms</td><td>部件测试要求 ≤10ms</td></tr>
<tr><td>过载能力</td><td>150%/60s，短时 200%/10s</td><td>应对液压泵与作动器启动</td></tr>
</tbody></table>
"""

WIDE_TABLE = """
<h2>频段与典型负载对照</h2>
<table>
<thead><tr><th>频段</th><th>典型负载</th><th>设计要点</th></tr></thead>
<tbody>
<tr><td>100–200Hz</td><td>特种电机、低频振动台、低频变压器</td><td>滤波电感按最低频率设计，低频稳压</td></tr>
<tr><td>200–400Hz</td><td>中频机组、超声换能器、电磁试验台</td><td>宽阻抗适配，谐振点跟踪</td></tr>
<tr><td>400–800Hz</td><td>感应透热、熔炼、航空延伸应用</td><td>大电流水冷，谐振自动跟踪</td></tr>
<tr><td>800–1200Hz</td><td>高速主轴、小件淬火、超声清洗</td><td>高频磁件、死区补偿</td></tr>
<tr><td>1200–2000Hz</td><td>表面淬火、高频激振、特种电机</td><td>SiC/高频 IGBT，水冷与低 ESR 电容</td></tr>
</tbody></table>
"""

SCENE_TABLE = """
<h2>三条供电路径对比</h2>
<table>
<thead><tr><th>方式</th><th>频率精度</th><th>适用场景</th><th>主要代价</th></tr></thead>
<tbody>
<tr><td>柴油发电机组</td><td>±1–2Hz，随负载漂移</td><td>无电网现场、移动供电、超大冲击负载</td><td>油料、噪声、排烟、维护</td></tr>
<tr><td>变频电源</td><td>±0.01Hz，稳压 ±1%</td><td>厂房固定测试台、精密负载、双频切换</td><td>前期投入较高</td></tr>
<tr><td>改造设备本体</td><td>不涉及</td><td>设备长期在国内使用</td><td>无法再模拟目的国参数</td></tr>
</tbody></table>
"""

TECH_TABLE = """
<h2>关键指标对照</h2>
<table>
<thead><tr><th>指标</th><th>常规水平</th><th>高标准</th><th>影响</th></tr></thead>
<tbody>
<tr><td>稳压精度</td><td>±1%</td><td>±0.5%</td><td>负载端电压稳定性</td></tr>
<tr><td>频率精度</td><td>±0.01Hz</td><td>±0.005Hz</td><td>转速与计时准确性</td></tr>
<tr><td>电压 THD</td><td>≤3%</td><td>≤1.5%</td><td>精密设备误动作</td></tr>
<tr><td>负载突变恢复</td><td>≤20ms</td><td>≤10ms</td><td>设备是否重启</td></tr>
<tr><td>过载能力</td><td>150%/60s</td><td>200%/10s</td><td>能否带电机直启</td></tr>
<tr><td>效率</td><td>93%</td><td>95%</td><td>运行电费与散热</td></tr>
</tbody></table>
"""

BRAND_TABLE = """
<h2>报价构成与比价口径</h2>
<table>
<thead><tr><th>项目</th><th>是否标配</th><th>对价格的影响</th></tr></thead>
<tbody>
<tr><td>主机（整流+逆变+控制）</td><td>标配</td><td>基准，随功率段与器件品牌变化</td></tr>
<tr><td>输出隔离变压器</td><td>选配</td><td>+8–15%，安全与共模抑制</td></tr>
<tr><td>双频切换 / 可编程</td><td>选配</td><td>+10–20%</td></tr>
<tr><td>防护升级（IP54/水冷）</td><td>选配</td><td>+10–25%</td></tr>
<tr><td>CE / 第三方型式试验</td><td>选配</td><td>+5–15%，含重测周期</td></tr>
<tr><td>英文文件包与出口包装</td><td>选配</td><td>+3–8%</td></tr>
</tbody></table>
"""

BASIC_TABLE = """
<h2>世界主要电网制式</h2>
<table>
<thead><tr><th>制式</th><th>代表国家</th><th>设备设计影响</th></tr></thead>
<tbody>
<tr><td>220/380V 50Hz</td><td>中国、东南亚多数、非洲多数</td><td>国内标准，出口需转换</td></tr>
<tr><td>230/400V 50Hz</td><td>欧盟、英国、澳大利亚、印度</td><td>电压略高，设备需 +5% 耐受</td></tr>
<tr><td>120/208/480V 60Hz</td><td>美国、加拿大、墨西哥</td><td>多电压等级，中性线必备</td></tr>
<tr><td>100/200V 50-60Hz</td><td>日本</td><td>双制式、双电压，需双频电源</td></tr>
<tr><td>127/220V 60Hz</td><td>巴西、沙特部分区域</td><td>单相 127V 需单独输出</td></tr>
</tbody></table>
"""

BRAND_TABLE_2 = """
<h2>同口径比价清单</h2>
<table>
<thead><tr><th>比价项</th><th>要写进询价单的内容</th><th>为什么影响价格</th></tr></thead>
<tbody>
<tr><td>容量与裕量</td><td>负载清单、同时系数、启动方式</td><td>容量定档决定器件与柜体规格</td></tr>
<tr><td>电压制式</td><td>输入/输出电压、相数、是否双压</td><td>双压与宽范围需加大器件裕量</td></tr>
<tr><td>频率功能</td><td>单频、双频切换、是否可编程</td><td>切换逻辑与预设增加控制成本</td></tr>
<tr><td>结构与散热</td><td>IP 等级、风冷/水冷、柜体尺寸</td><td>防护与冷却方式直接影响结构成本</td></tr>
<tr><td>文件与认证</td><td>英文说明书、CE、型式试验报告</td><td>认证与翻译需额外周期与费用</td></tr>
<tr><td>交付条件</td><td>交货地、包装、调试、质保期</td><td>运费、调试与质保都是成本</td></tr>
</tbody></table>
"""

BRAND_TABLE_3 = """
<h2>典型采购流程与时间</h2>
<table>
<thead><tr><th>阶段</th><th>主要工作</th><th>常规耗时</th></tr></thead>
<tbody>
<tr><td>需求确认</td><td>负载清单、目的国电网、功能与认证</td><td>3–5 天</td></tr>
<tr><td>技术方案</td><td>容量核算、拓扑与配置、报价</td><td>2–5 天</td></tr>
<tr><td>合同与预付款</td><td>技术协议、验收标准、付款</td><td>1–3 天</td></tr>
<tr><td>生产</td><td>器件采购、装配、调试</td><td>7–20 天</td></tr>
<tr><td>出厂试验</td><td>绝缘、耐压、空载满载、保护动作</td><td>3–5 天</td></tr>
<tr><td>包装发运</td><td>熏蒸/免熏蒸木箱、干燥剂、单据</td><td>2–3 天</td></tr>
</tbody></table>
"""

TECH_TABLE_2 = """
<h2>故障现象与可能原因</h2>
<table>
<thead><tr><th>现象</th><th>可能原因</th><th>排查顺序</th></tr></thead>
<tbody>
<tr><td>启动即跳闸</td><td>启动电流超限、负载短路</td><td>断开负载空载→查负载绝缘→查过载曲线</td></tr>
<tr><td>输出电压偏低</td><td>输入欠压、滤波电感饱和</td><td>测输入电压→测满载输出→查电感温升</td></tr>
<tr><td>THD 偏高</td><td>滤波电容衰减、负载非线性</td><td>换阻性负载复测→测电容容量与 ESR</td></tr>
<tr><td>过温报警</td><td>滤网堵塞、环境超温、风机衰减</td><td>清灰→测风量→测进出风温差</td></tr>
<tr><td>频率漂移</td><td>晶振老化、控制板受扰</td><td>对比设定值→查接地与屏蔽→换控制板</td></tr>
<tr><td>三相不平衡报警</td><td>单相负载过大、缺相</td><td>测三相电流→查进线断路器→查负载分配</td></tr>
</tbody></table>
"""

TECH_TABLE_3 = """
<h2>安装环境要求</h2>
<table>
<thead><tr><th>项目</th><th>要求</th><th>不满足的后果</th></tr></thead>
<tbody>
<tr><td>环境温度</td><td>-5–40℃（40℃ 以上降额）</td><td>高温降额、过温保护</td></tr>
<tr><td>相对湿度</td><td>≤90%，无凝露</td><td>绝缘下降、爬电</td></tr>
<tr><td>海拔</td><td>≤2000m（以上降额 5–8%/1000m）</td><td>散热能力下降</td></tr>
<tr><td>通风空间</td><td>前后 ≥800mm，进风口不遮挡</td><td>风量不足、局部过热</td></tr>
<tr><td>粉尘与腐蚀</td><td>无导电粉尘、无腐蚀性气体</td><td>滤网堵塞、端子锈蚀</td></tr>
<tr><td>接地</td><td>接地电阻 ≤4Ω，单点汇接</td><td>漏保误动、共模干扰</td></tr>
</tbody></table>
"""

BASIC_TABLE_2 = """
<h2>频率对设备参数的影响</h2>
<table>
<thead><tr><th>参数</th><th>50Hz → 60Hz</th><th>60Hz → 50Hz</th></tr></thead>
<tbody>
<tr><td>同步转速</td><td>升高 20%</td><td>降低 16.7%</td></tr>
<tr><td>磁通（电压不变）</td><td>下降约 17%</td><td>上升约 20%</td></tr>
<tr><td>风机风量</td><td>升高 20%</td><td>降低 17%</td></tr>
<tr><td>水泵扬程</td><td>升高 44%</td><td>降低 31%</td></tr>
<tr><td>轴功率（平方转矩）</td><td>升高 73%</td><td>降低 42%</td></tr>
<tr><td>变压器铁损</td><td>升高</td><td>降低</td></tr>
</tbody></table>
"""

CAT_TABLE = {
    "50→60Hz": [GRID_TABLE, IMPORT_TABLE], "60→50Hz": [IMPORT_TABLE, GRID_TABLE],
    "400Hz": [HZ400_TABLE, TECH_TABLE], "100–2000Hz": [WIDE_TABLE, TECH_TABLE],
    "场景": [SCENE_TABLE, GRID_TABLE], "技术选型": [TECH_TABLE, TECH_TABLE_2, TECH_TABLE_3],
    "交易品牌": [BRAND_TABLE, BRAND_TABLE_2, BRAND_TABLE_3], "频率知识": [BASIC_TABLE, BASIC_TABLE_2],
    "English": [GRID_TABLE, IMPORT_TABLE],
}

# 接线 / 安装段落（按类别，多个变体）
WIRING = {
    "50→60Hz": [
        "<h2>接线与安装</h2><p>输入侧按三相四线接入，断路器按额定电流 1.25 倍选型，进线端加装浪涌保护器；输出侧 U/V/W/N/PE 五线制，中性线截面不小于相线的一半。负载为电机时输出电缆按额定电流 1.3 倍选型，长度超过 50m 需复核压降不超过 3%。柜体前后留 800mm 检修空间，进风口不得被遮挡，环境温度超过 40℃ 时按降额曲线使用。</p><p>安装完成后先做绝缘电阻与相序核对，再空载升压到设定值，确认频率稳定在 60.00Hz 后再带载。带载顺序建议 25%→50%→75%→100% 分级加载，每级运行 15 分钟观察电流与温升，异常时立即降载排查。</p>",
        "<h2>接线与安装</h2><p>三相输入 L1/L2/L3/N/PE，输出 U/V/W/N/PE；若负载为三相三线设备，中性点须在电源内部形成，输出端不得悬空。接地采用单点汇接，PE 线径按相线一半选取且不小于 4mm²，接地电阻 ≤4Ω。多台设备共用一个测试台时，各设备外壳汇接到同一接地排，避免地环路造成漏保误动。</p><p>电缆选择上，60Hz 下的集肤效应比 50Hz 略明显，长距离供电按载流量降 5% 核算。调试时先确认相序（用相序表，不靠试转），再设定输出电压与频率，最后带载验证。</p>",
    ],
    "60→50Hz": [
        "<h2>接线与安装</h2><p>输入侧按设备原制式接线：美标 480V 多为三相三线或四线，接线前用万用表确认 N 与 PE 的关系；输出侧按国内 380V 三相四线 + PE，中性线必须可靠连接。若原设备为三相三线且外壳接地，输出侧中性点由电源内部形成，禁止悬空或与 PE 短接。</p><p>改造前记录原设备的相序、接地方式与控制回路取电点，改造后逐项核对。首次通电建议先断开主电机，只给控制回路送电，确认 PLC 与仪表正常后再接入动力回路，避免控制电源异常导致误动作。</p>",
        "<h2>接线与安装</h2><p>降压降频一体机通常输入三相三线（480V/440V/600V），输出三相四线 380V。输入电缆按最大输入电流选型并校核短路分断能力；输出侧若带多台设备，建议用母线槽分配，每台设备独立断路器与电流监测。隔离变压器按需配置，用于制式转换与共模抑制。</p><p>接地方面，输入与输出 PE 均接柜体接地排，柜内不得出现 N-PE 重复连接。调试顺序：绝缘测试→空载设定→分级加载→满载连续 2 小时→记录温升与 THD。</p>",
    ],
    "400Hz": [
        "<h2>接线与安装</h2><p>400Hz 输出电缆必须按集肤效应修正：同截面下载流量比工频低 10–15%，长度超过 20m 时压降明显，需加粗截面或缩短距离。航空插头按机型指定型号配置，插头锁紧后方可送电，拔插前必须先断电，严禁带电操作。</p><p>柜体接地按机库规范执行，接地电阻 ≤10Ω，屏蔽层单端接地（电源侧）。机坪安装需做防盐雾处理，进出风口加防雨百叶，季度检查插头与电缆绝缘。</p>",
        "<h2>接线与安装</h2><p>三相 200V/400Hz 输出采用三相四线，中性线按相线同截面配置（400Hz 下谐波电流较大）。并机扩容时各机输出电缆等长、同截面，避免阻抗差产生环流；控制线用屏蔽双绞并单点接地。</p><p>上电顺序：控制电源→空载输出→带载分级（25%/50%/75%/100%）→连续运行。每次带载前确认输出电压频率稳定，避免冲击航电负载。</p>",
    ],
    "100–2000Hz": [
        "<h2>接线与安装</h2><p>输出电缆按工作频率选择：200Hz 以下可用常规铜缆，400Hz 以上建议用高频专用电缆或同轴结构，屏蔽层单端接地。感应加热类负载用同轴铜排或水冷电缆连接感应圈，长度尽量短，减少高频附加损耗。</p><p>水冷机型需接入循环水，流量按每 kW 损耗 1.5–2 L/min，进水温度 ≤35℃，并配流量与温度双保护。上电前确认水路畅通，缺水保护动作正常；停机后保持水泵运行 3–5 分钟，带走余热。</p>",
        "<h2>接线与安装</h2><p>宽频输出对电缆阻抗敏感，长距离供电会导致高频段电压跌落，建议电源靠近负载布置，距离超过 10m 时按频率上限复核压降。容性负载（超声换能器）必须经匹配变压器接入，禁止直接并接在输出端。</p><p>调试时先空载验证各频点输出，再逐频点带载；扫频测试要记录每个频点的电压、电流与 THD，出现谐振放大时立即停止并调整滤波参数。</p>",
    ],
    "场景": [
        "<h2>现场实施要点</h2><p>现场实施先做三件事：核对进线容量与断路器、测量接地电阻、确认负载清单与实际功率。三项都与设计不符时先整改再送电，不要用电源去“迁就”现场。分区供电的场合，各区独立断路器并标注清晰，避免误操作。</p><p>调试记录要包含日期、环境温度、输入电压、输出设定值、各级负载电流与温升。连续运行 4–8 小时后复测一次，确认无漂移再交付。</p>",
        "<h2>现场实施要点</h2><p>移动式或集装箱式设备到场后，先检查运输锁定件是否拆除、铜排是否松动、绝缘是否受潮；海运到货需先测绝缘并静置 24 小时再通电。现场配电按“总开关—分区开关—设备开关”三级配置，每级标注容量与用途。</p><p>与既有系统并网或切换时，必须做机械与电气联锁，禁止变频输出与市电并列。切换试验至少做三次，确认无环流与反送电。</p>",
    ],
    "技术选型": [
        "<h2>现场调试步骤</h2><p>调试分五步：核对铭牌与接线、测绝缘与接地、空载设定输出、分级加载、连续运行记录。每步完成后再进入下一步，任一步异常立即停机检查，不要带着疑问继续加负载。</p><p>分级加载按 25%、50%、75%、100% 各 30 分钟，记录每级的输入电压、输出电流与散热器温度；满载后连续 2 小时，复测 THD 与电压偏差。数据填入验收表，作为交付依据。</p>",
        "<h2>落地检查清单</h2><p>设计阶段：确认输出电压/频率范围覆盖全部工况、容量按最大单台启动冲击校核、滤波与散热按最恶劣环境设计、保护阈值与负载特性匹配。采购阶段：核对器件品牌与降额、确认随机文件齐全、约定验收测试项目。</p><p>安装阶段：绝缘与耐压测试、相序核对、接地连续性检查、空载与分级加载。运维阶段：每季度清灰、每年测绝缘与电容容量、每两年校准仪表。把四个阶段写成表格，责任到人。</p>",
        "<h2>落地检查清单</h2><p>选型表要能复核：负载清单、功率因数、启动方式、同时系数、环境温度五项缺一不可。参数表要能对照：输出电压范围、频率范围、THD、过载曲线、效率、防护等级。技术协议要能验收：每项指标写明测试条件与判定值。</p><p>常见返工原因排前三的是：容量不足（未算启动冲击）、制式不符（未确认相数）、环境未降额（高温高海拔）。这三项在图纸阶段就能排除。</p>",
    ],
    "交易品牌": [
        "<h2>合同与质保要点</h2><p>合同应写明型号与容量、电压频率设定、随机文件清单、验收项目与判定值、质保期限与响应时限、备件清单与价格。技术协议作为附件，参数变更需双方书面确认，避免口头承诺无法追溯。</p><p>质保期内出现故障，先按随机文件排查并记录现象与数据，再联系厂家；自行拆机可能导致质保失效。建议在采购时一并约定备件包（风机、滤网、保险、控制板），缩短停机时间。</p>",
        "<h2>采购与验收要点</h2><p>询价时提供完整工况表，要求分项报价（主机、变压器、柜体、附件、运费、调试），并注明交期起算点。合同中写明验收标准、质保范围、备件清单与响应时限。到货后按清单核对型号、容量、电压频率设定与随机文件。</p><p>验收测试至少包含：绝缘电阻、耐压、空载输出、满载输出与 THD、保护动作、连续运行 2 小时。测试记录双方签字，作为质保依据。</p>",
        "<h2>采购与验收要点</h2><p>比价必须同口径：同一份需求表、同一套验收标准、同样的文件与认证要求。低价往往意味着减配——滤波少一级、散热小一号、保护少两项，这些在满载与高温时才暴露。</p><p>付款方式建议 30% 预付、60% 发货前、10% 验收后；定制项目可分设计确认、样机、批量三段付款，降低双方风险。</p>",
    ],
    "频率知识": [
        "<h2>怎么用在选型上</h2><p>把频率知识转成选型动作只有三步：查目的国制式、查设备铭牌、查内部是否有工频部件。三步结论一致时直接选机型；出现矛盾时以设备铭牌为准，因为铭牌是厂家对使用条件的承诺。</p><p>现场遇到“能用但不正常”的情况，优先怀疑频率与电压的组合，而不是设备故障。记录实测电压、频率、电流与波形，比反复换件更有效。</p>",
        "<h2>怎么用在选型上</h2><p>频率不是孤立参数：它同时影响转速、磁通、损耗与计时。判断一台设备能否跨制式使用，看三个特征——是否有工频电机、是否有工频变压器、是否用电网频率计时。三者有其一，就必须做频率转换。</p><p>出口项目建议在技术协议里附一张“目的国电网表”，把电压、频率、相数、插头标准写清楚，避免生产与测试各按各的理解执行。</p>",
    ],
    "English": [
        "<h2>Installation notes</h2><p>Connect input L1/L2/L3/N/PE and output U/V/W/N/PE; size the breaker at 1.25× rated current and fit a surge arrester at the incoming terminals. Neutral conductor should be at least half the phase conductor cross-section, equal for heavily non-linear loads. Keep 800mm service clearance front and rear, and de-rate above 40°C ambient.</p><p>Commission in stages: insulation and phase-sequence check, no-load run at the set point, then 25/50/75/100% load steps of 15 minutes each, logging current and temperature.</p>",
    ],
}

PITFALL_INTRO = "<h2>常见误区</h2>"


def pitfalls_html(pits):
    return PITFALL_INTRO + "<ul>" + "".join(f"<li>{x}</li>" for x in pits) + "</ul>"


def faq_html(pairs):
    return "<h2>常见问题</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in pairs)


def article_jsonld(title, desc, url, kw, img, cat):
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": desc,
        "url": T.SITE + url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": T.SITE + url},
        "datePublished": TODAY,
        "dateModified": TODAY,
        "inLanguage": "zh-CN" if not url.startswith("/en/") else "en",
        "image": T.SITE + img,
        "articleSection": cat,
        "keywords": kw,
        "author": {"@type": "Organization", "name": T.COMPANY + "技术部", "parentOrganization": {"@type": "Organization", "name": T.COMPANY}},
        "reviewedBy": {"@type": "Organization", "name": T.COMPANY},
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".kf-tldr", "h1"]},
        "publisher": {"@type": "Organization", "name": T.COMPANY, "logo": {"@type": "ImageObject", "url": T.SITE + "/assets/img/logo.png"}},
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".kf-tldr", "h2"]},
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


# ---------------- 产品页 ----------------
FAM_SPEC = {
    "export": [("输入", "三相四线 380V/50Hz（可定制 220V 单相）"), ("输出频率", "60Hz（45–65Hz 可调）"),
               ("输出电压", "0–520V 连续可调"), ("输出波形", "纯正弦波，THD ≤3%"),
               ("稳压精度", "±1%"), ("频率精度", "±0.01Hz"), ("过载能力", "150%/60s，200%/10s"),
               ("效率", "≥93%"), ("防护等级", "IP21（可选 IP54）"), ("冷却", "强制风冷（可选水冷）")],
    "import": [("输入", "三相三线/四线 480V、440V、600V/60Hz"), ("输出频率", "50Hz"),
               ("输出电压", "0–520V 连续可调"), ("输出波形", "纯正弦波，THD ≤3%"),
               ("稳压精度", "±1%"), ("频率精度", "±0.01Hz"), ("过载能力", "150%/60s"),
               ("效率", "≥93%"), ("防护等级", "IP21（可选 IP54）"), ("冷却", "强制风冷")],
    "dual": [("输入", "220V/380V 50Hz"), ("输出频率", "50Hz / 60Hz 一键切换"),
             ("输出电压", "0–520V 可调，支持多国预设"), ("切换时间", "≤1s（先断负载）"),
             ("稳压精度", "±1%"), ("频率精度", "±0.01Hz"), ("过载能力", "150%/60s"),
             ("效率", "≥93%"), ("防护等级", "IP21"), ("冷却", "强制风冷")],
    "hz400": [("输入", "三相 380V/50Hz"), ("输出频率", "400Hz（380–420Hz 可调）"),
              ("输出电压", "115V 相电压 / 200V 线电压"), ("波形失真", "THD ≤3%（精密型 ≤1.5%）"),
              ("频率精度", "±0.1Hz"), ("三相不平衡度", "≤2%"), ("瞬态恢复", "≤20ms"),
              ("过载能力", "150%/60s，短时 200%/10s"), ("效率", "≥90%"), ("冷却", "强制风冷")],
    "wide": [("输入", "三相 380V/50Hz"), ("输出频率", "40–2000Hz（按型号分段）"),
             ("输出电压", "0–520V 可调"), ("输出波形", "纯正弦波，THD ≤3%"),
             ("频率精度", "±0.1Hz（可编程型 ±0.01Hz）"), ("稳压精度", "±1%"),
             ("过载能力", "150%/60s"), ("效率", "≥90%"), ("冷却", "风冷 / 水冷（按功率）"), ("防护等级", "IP21–IP54")],
    "special": [("输入", "三相 380V/50Hz"), ("输出频率", "25Hz / 16.7Hz（按型号）"),
                ("输出电压", "按被试品配置（低压 1.2kV 或升压至 15kV）"), ("频率精度", "±0.1Hz"),
                ("相位精度", "±1°"), ("冗余", "双机热备，切换 ≤20ms"), ("过载能力", "150%/60s"),
                ("效率", "≥90%"), ("冷却", "强制风冷"), ("防护等级", "IP21")],
    "cvcf": [("输入", "三相四线 380V/50Hz"), ("输出频率", "50Hz（锁定）"),
             ("输出电压", "380V ±1%（0–520V 可调）"), ("波形失真", "THD ≤3%"),
             ("频率精度", "±0.01Hz"), ("负载突变恢复", "≤20ms"), ("过载能力", "150%/60s"),
             ("效率", "92–94%"), ("防护等级", "IP21"), ("冷却", "强制风冷")],
}


def spec_table(p):
    rows = p.get("spec_rows") or FAM_SPEC.get(p["fam"]) or FAM_SPEC["export"]
    trs = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in rows)
    return (f"<h2>{p['name']}技术参数</h2><table><thead><tr><th>项目</th><th>规格</th></tr></thead>"
            f"<tbody>{trs}</tbody></table>"
            f'<p class="note">说明：以上为系列典型参数，容量 {p["cap"]}；具体电压、频率与结构以技术协议与出厂铭牌、检测报告为准。</p>')


def product_tldr(p):
    iv, if_ = p.get("in_v") or "380V", p.get("in_f") or "50Hz"
    ov, of = p.get("out_v") or "", p.get("out_f") or ""
    io = p.get("i_out") or ""
    items = [f"输入 {iv}/{if_} → 输出 {ov}/{of}（{p.get('phase','三相四线')}），容量 {p['cap']}。",
             f"输出额定电流约 {io}A，进线断路器按输入电流 1.25 倍选取，N 线不小于相线 1.45 倍。",
             "选型核对电压、频率、相数三项铭牌，按启动冲击与同时系数取容量；环温超 40℃ 或海拔超 2000m 需降额。"]
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f'<div class="kf-tldr"><p class="kf-tldr-h"><strong>要点速读</strong></p><ul>{lis}</ul></div>'


def build_product_page(p, root="../../"):
    apps = "".join(f"<li>{a}</li>" for a in p["apps"])
    body_html = p.get("body_html")
    if body_html is None:
        body_html = f"""
<p>{p["intro"]}</p>
<h2>适用场景</h2>
<ul>{apps}</ul>
{spec_table(p)}
<h2>选型三个要点</h2>
<p>第一，先按目的国电网定电压与频率，再按设备铭牌核对；两者不一致时以设备铭牌为准，因为铭牌是厂家对使用条件的承诺。第二，容量按“稳态总容量 × 同时系数”和“最大单台启动冲击”两者取大，再乘 1.15 裕量；本机型容量区间为 {p["cap"]}。第三，环境温度超过 40℃、海拔超过 2000m 或防护升级时，按降额曲线反算容量，不要用标称值直接带满载。</p>
<p>{p["wiring"]}</p>
<h2>订货须知</h2>
<p>下单需提供六项信息：一是目的国或使用电网的电压、频率与相数；二是负载清单与单台最大功率；三是启动方式（直启、星三角、软启、变频）；四是使用环境（温度、海拔、粉尘与防护要求）；五是认证与文件要求（CE、第三方型式试验、英文说明书）；六是交货地、包装方式与交期。若现场已有变压器、稳压器或发电机组，请一并说明，便于核算配合方式与保护联锁。报价按主机、附件、运费与调试分项给出，便于逐项核对。</p>
<h2>验收与记录</h2>
<p>到货先核对铭牌与合同、清点随机文件（说明书、接线图、出厂试验报告、合格证、备件清单）；再做绝缘电阻（≥2MΩ）与相序核对；通电后空载验证输出电压与频率，分级加载 25%/50%/75%/100% 各 30 分钟，满载连续运行 2 小时并记录温升与 THD。全部项目通过后签署验收单，测试记录随设备归档，作为后续维保与责任划分的依据。</p>
<p>运行维护上，每季度清理进风口滤网并检查风机，每年测一次绝缘与电容容量，每两年校准仪表。出现“夏天带不满载”的情况，优先检查散热与滤网，而不是直接判断容量不足。</p>
<h2>常见误区</h2>
<ul>
<li>只核对频率忽略电压制式，导致输出端过压或欠压</li>
<li>按设备铭牌功率直接相加选型，忽略启动电流与功率因数</li>
<li>省掉中性线或把 N 与 PE 重复短接，造成漏保误动与制式不匹配</li>
</ul>
<h2>常见问题</h2>
<h3>容量怎么核算？</h3><p>负载视在功率（kW÷功率因数）乘同时系数 0.6–0.8，再按最大单台启动电流校核，最后乘 1.15 裕量。</p>
<h3>能不能按目的国电网定制？</h3><p>可以，输出电压、频率、相数、插头与文件语言均可按项目配置。</p>
<h3>交期多久？</h3><p>常规机型 7–15 天，非标配置 20–45 天，含认证与出口包装另计。</p>
"""
    p_meta = {"path": f"products/{p['slug']}.html", "title": p["title"], "desc": p["desc"],
              "keywords": p["kw"], "h1": p["h1"], "sub": p["sub"], "banner": p["banner"],
              "crumb": [("产品中心", "/products/"), (p["name"], f"/products/{p['slug']}.html")],
              "kind": "product", "product": p, "body": product_tldr(p) + body_html}
    return p_meta


# ---------------- 文章页 ----------------
REL_BLOCK_TMPL = """
<h2>相关页面</h2>
<p>把本站的相关资料串起来看，选型会更完整：{links}。</p>
"""


def related_links(art, all_arts):
    pool = [a for a in all_arts if a["cat"] == art["cat"] and a["slug"] != art["slug"]]
    picks = [pool[(h(art["slug"]) + i * 7) % len(pool)] for i in range(min(3, len(pool)))] if pool else []
    links = [f'<a href="/news/{a["slug"]}.html">{a["title"]}</a>' for a in picks]
    return "、".join(links)


def tldr_html(art):
    """要点速读区块：GEO/AI 引用友好，放在正文导语之后。"""
    faq_a = art["faqs"][0][1] if art.get("faqs") else ""
    pit = art["pits"][0] if art.get("pits") else ""
    items = [art["lede"][:96], faq_a[:104], pit[:104]]
    lis = "".join(f"<li>{x}</li>" for x in items if x)
    return f'<div class="kf-tldr"><p class="kf-tldr-h"><strong>要点速读</strong></p><ul>{lis}</ul></div>'


def build_article_body(art, all_arts, idx=0):
    paras = "".join(f"<p>{x}</p>" for x in art["paras"])
    tbl_list = CAT_TABLE.get(art["cat"], [""])
    table = tbl_list[idx % len(tbl_list)]
    wl = WIRING.get(art["cat"], WIRING["技术选型"])
    wiring = wl[(idx * 2 + 1) % len(wl)]
    links = related_links(art, all_arts)
    body = (f"<p><strong>{art['lede']}</strong></p>{tldr_html(art)}{paras}{art.get('extra_html','')}"
            f"{table}{wiring}{pitfalls_html(art['pits'])}{faq_html(art['faqs'])}")
    body += (f'<h2>相关页面</h2><p>继续看：{links}；产品选型可对照 '
             f'<a href="{fix_link(art["link"])}">对应产品与方案页</a>，'
             f'或到<a href="/selection.html">选型与下载</a>取参数表。</p>')
    return body


def build_article_page(art, all_arts, root="../../", idx=0):
    p_meta = {"path": f"news/{art['slug']}.html", "title": art["title"] + " - 科嘉电气",
              "desc": art["lede"][:75], "keywords": art["kw"], "h1": art["title"],
              "sub": art["lede"][:60], "banner": pick(["banner-1.webp", "banner-2.webp", "banner-3.webp", "banner-4.webp", "banner-5.webp", "banner-6.webp"], art["slug"]),
              "crumb": [("新闻与技术", "/news/"), (CAT_NAME[art["cat"]], f"/news/{cat_slug(art['cat'])}/"), (art["title"][:18] + "…", f"/news/{art['slug']}.html")],
              "kind": "article", "body": build_article_body(art, all_arts, idx), "art": art}
    return p_meta



def _pager(base, pg, total, max_links=7):
    """站内分页条；base 形如 /news/50-60hz/"""
    if total <= 1:
        return ""
    def url(n):
        return base if n == 1 else f"{base}page-{n}.html"
    parts = []
    if pg > 1:
        parts.append(f'<a class="btn btn-ghost" href="{url(pg-1)}">上一页</a>')
    lo = max(1, pg - max_links // 2)
    hi = min(total, lo + max_links - 1)
    for n in range(lo, hi + 1):
        cls = "btn btn-primary" if n == pg else "btn btn-ghost"
        parts.append(f'<a class="{cls}" href="{url(n)}">{n}</a>')
    if pg < total:
        parts.append(f'<a class="btn btn-ghost" href="{url(pg+1)}">下一页</a>')
    return ('<div class="pager" style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;'
            'align-items:center;margin-top:36px">' + "".join(parts) +
            f'<span style="font-size:13px;color:#94a3b8;margin-left:8px">{pg}/{total}</span></div>')


def cat_slug(cat):
    return {"50→60Hz": "50-60hz", "60→50Hz": "60-50hz", "400Hz": "400hz",
            "100–2000Hz": "wideband", "场景": "scenario", "技术选型": "tech",
            "交易品牌": "buying", "频率知识": "basics", "English": "en"}.get(cat, "misc")


def render_article(p, root="../../"):
    art = p["art"]
    pairs = art["faqs"]
    jsonld = (T.org_jsonld(root) + T.breadcrumb_jsonld([("首页", "/")] + [(n, u) for n, u in p["crumb"]])
              + article_jsonld(art["title"], p["desc"], "/" + p["path"], art["kw"],
                               "/assets/img/gallery/g-test-3.webp", CAT_NAME[art["cat"]])
              + T.faq_jsonld(pairs)
              + (T.howto_jsonld(art["title"], art["howto"], 30) if art.get("howto") else ""))
    body = T.page_hero(p["h1"], p["sub"], p["banner"], p["crumb"][:-1], root)
    body += f"""
<section class="sec"><div class="wrap"><div class="two-col">
  <div><div class="prose">{p['body']}</div></div>
  <aside>
    <div class="side-card"><h4>本栏目</h4><ul>
      <li><a href="{root}news/{cat_slug(art['cat'])}/">{CAT_NAME[art['cat']]}全部文章</a></li>
      <li><a href="{root}news/">新闻与技术总览</a></li>
      <li><a href="{root}frequency/">频率知识库</a></li>
      <li><a href="{root}products/">产品中心</a></li>
    </ul></div>
    <div class="side-cta"><h4>要一份具体方案？</h4>
      <p>把目的国、电压、频率、负载与容量发过来，工程师按工况回复配置与报价。</p>
      <a class="btn btn-primary" href="{root}contact.html">在线询盘</a>
      <p style="margin-top:14px;font-size:13px">电话 / 微信：{T.PHONE_SHOW}</p></div>
    <div class="side-card" style="text-align:center"><h4>微信扫码咨询</h4>
      <img src="{root}assets/img/wechat-qr.webp" alt="微信二维码" style="width:170px;margin:0 auto;border-radius:8px"></div>
  </aside>
</div></div></section>
{B.form_band(root)}
"""
    return B.shell(p, root, body, jsonld)


# ---------------- 写文件 ----------------
def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def render_url(path):
    depth = path.count("/")
    root = "../" * depth
    if path == "index.html":
        return "index.html"
    return root


def build_all():
    written = []
    # 产品页
    for p in PRODUCTS:
        p_meta = build_product_page(p)
        html = B.render_detail(p_meta, "../")
        write(p_meta["path"], html)
        written.append(p_meta["path"])
    # 中文文章
    for i, art in enumerate(ARTS_ZH):
        p_meta = build_article_page(art, ARTS_ZH, idx=i)
        write(p_meta["path"], render_article(p_meta, "../"))
        written.append(p_meta["path"])
    # 英文文章
    for i, art in enumerate(ARTS_EN):
        p_meta = build_article_page(art, ARTS_EN, idx=i)
        p_meta["path"] = f"en/news/{art['slug']}.html"
        body_html = B.en_shell(p_meta["path"], p_meta["title"], p_meta["desc"], p_meta["keywords"],
                               p_meta["h1"], p_meta["sub"], p_meta["banner"], "")[0]
        # 用英文 shell 包正文
        root = "../../"
        head = T.head(p_meta["title"], p_meta["desc"], p_meta["keywords"], "/" + p_meta["path"],
                      T.org_jsonld(root) + T.breadcrumb_jsonld([("Home", "/en/"), ("News", "/en/news/"), (p_meta["h1"], "/" + p_meta["path"])])
                      + T.faq_jsonld(art["faqs"]), root).replace('lang="zh-CN"', 'lang="en"')
        hero = f"""<section class="page-hero" style="background-image:url('{root}assets/img/banners/{p_meta['banner']}')">
  <div class="wrap"><div class="crumb"><a href="{root}en/">Home</a><span>/</span><a href="{root}en/news/">News</a><span>/</span></div>
  <h1>{p_meta['h1']}</h1><p>{p_meta['sub']}</p></div>
</section>"""
        body_html = head + T.topbar(root, "en") + T.header(root, "en") + hero
        body_html += f'<section class="sec"><div class="wrap"><div class="prose" style="max-width:880px">'
        body_html += f"<p><strong>{art['lede']}</strong></p>" + "".join(f"<p>{x}</p>" for x in art["paras"])
        body_html += pick(CAT_TABLE["English"], art["slug"], 3)
        body_html += "".join(WIRING["English"])
        body_html += "<h2>Common pitfalls</h2><ul>" + "".join(f"<li>{x}</li>" for x in art["pits"]) + "</ul>"
        body_html += "<h2>FAQ</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in art["faqs"])
        body_html += f'<h2>Contact</h2><p>Send destination country, voltage, frequency, load type and capacity to <a href="{root}en/contact.html">our inquiry form</a>.</p>'
        body_html += "</div></div></section>" + T.footer(root, "en") + T.float_cs(root, "en")
        write(p_meta["path"], body_html)
        written.append(p_meta["path"])

    # ---- 栏目页（中文，分页）----
    cats = {}
    for art in ARTS_ZH:
        cats.setdefault(art["cat"], []).append(art)
    PER = 48
    for cat, arts in cats.items():
        cs = cat_slug(cat)
        ordered = sorted(arts, key=lambda a: h(a["slug"]))
        pages_total = max(1, (len(ordered) + PER - 1) // PER)
        for pg in range(1, pages_total + 1):
            chunk = ordered[(pg - 1) * PER: pg * PER]
            cards = "".join(
                f'<a class="p-card reveal" href="/news/{a["slug"]}.html"><div class="p-body"><h3>{a["title"]}</h3>'
                f'<p>{a["lede"][:78]}…</p><span class="p-more">阅读全文</span></div></a>' for a in chunk)
            pager = _pager(f"/news/{cs}/", pg, pages_total)
            rel = "../../"
            name = f"{CAT_NAME[cat]}" if pg == 1 else f"{CAT_NAME[cat]}（第 {pg} 页）"
            html = T.head(f"{name}｜变频变压电源技术文章 - 科嘉电气",
                          f"{CAT_NAME[cat]}相关技术文章共 {len(arts)} 篇，第 {pg}/{pages_total} 页：选型、接线、验收与常见误区，覆盖 50Hz/60Hz/400Hz/100–2000Hz 变频变压电源。",
                          f"{CAT_NAME[cat]},变频电源,频率转换", f"/news/{cs}/" + ("" if pg == 1 else f"page-{pg}.html"),
                          T.org_jsonld(rel) + T.breadcrumb_jsonld(
                              [("首页", "/"), ("新闻与技术", "/news/"), (CAT_NAME[cat], f"/news/{cs}/")]), rel)
            html += T.topbar(rel) + T.header(rel)
            html += T.page_hero(name, f"共 {len(arts)} 篇，当前第 {pg}/{pages_total} 页。", "banner-2.webp",
                                [("新闻与技术", "/news/")], rel)
            html += f'<section class="sec"><div class="wrap"><div class="grid g2">{cards}</div>{pager}</div></section>'
            html += T.footer(rel) + T.float_cs(rel)
            path = f"news/{cs}/index.html" if pg == 1 else f"news/{cs}/page-{pg}.html"
            write(path, html)
            written.append(path)

    # ---- 全站文章归档（分页，用于内链与爬虫入口）----
    all_sorted = sorted(ARTS_ZH, key=lambda a: h(a["slug"]))
    total_pages = max(1, (len(all_sorted) + 120 - 1) // 120)
    for pg in range(1, total_pages + 1):
        chunk = all_sorted[(pg - 1) * 120: pg * 120]
        items = "".join(
            f'<li><a href="/news/{a["slug"]}.html">{a["title"]}</a>'
            f'<span style="color:#94a3b8;font-size:13px"> · {CAT_NAME[a["cat"]]}</span></li>' for a in chunk)
        rel = "../../"
        html = T.head(f"文章总目录 第 {pg}/{total_pages} 页｜变频变压电源技术资料 - 科嘉电气",
                      f"变频变压电源技术文章总目录，共 {len(all_sorted)} 篇，第 {pg} 页，含 50Hz/60Hz 转换、400Hz 航空、宽频与特殊频率的选型、接线、验收与故障处理。",
                      "变频电源文章目录,频率转换资料", f"/news/all/page-{pg}.html",
                      T.org_jsonld(rel) + T.breadcrumb_jsonld([("首页", "/"), ("新闻与技术", "/news/"), ("文章总目录", "/news/all/")]), rel)
        html += T.topbar(rel) + T.header(rel)
        html += T.page_hero(f"文章总目录（第 {pg}/{total_pages} 页）", f"共 {len(all_sorted)} 篇技术文章，按页索引。",
                            "banner-1.webp", [("新闻与技术", "/news/")], rel)
        html += (f'<section class="sec"><div class="wrap"><div class="prose"><ul style="columns:2;column-gap:36px">'
                 f'{items}</ul>{pager}</div></div></section>')
        html += T.footer(rel) + T.float_cs(rel)
        write(f"news/all/page-{pg}.html", html)
        written.append(f"news/all/page-{pg}.html")

    # ---- 新闻总览 ----
    latest = all_sorted[:24]
    items = "".join(
        f'<a class="news-item reveal" style="display:flex" href="../news/{a["slug"]}.html">'
        f'<div class="news-date"><b>30</b>2026-12</div>'
        f'<div><h3>{a["title"]}</h3><p>{a["lede"][:90]}…</p></div>'
        f'<span style="color:var(--blue);font-weight:600">{CAT_NAME[a["cat"]]}</span></a>'
        for a in latest)
    cat_links = "".join(
        f'<a class="btn btn-ghost" style="margin:0 8px 8px 0" href="../news/{cat_slug(c)}/">'
        f'{CAT_NAME[c]}（{len(v)}）</a>' for c, v in cats.items())
    html = T.head(f"新闻与技术｜变频变压电源选型、接线与验收资料（共 {len(ARTS_ZH)} 篇） - 科嘉电气",
                  f"变频变压电源技术文章总览：50Hz/60Hz 频率转换、400Hz 航空电源、100–2000Hz 宽频与特种频率，共 {len(ARTS_ZH)} 篇，含选型、容量核算、接线、验收与常见误区。",
                  "变频电源技术文章,50Hz转60Hz,400Hz电源,宽频电源", "/news/",
                  T.org_jsonld("../../") + T.breadcrumb_jsonld([("首页", "/"), ("新闻与技术", "/news/")]), "../../")
    html += T.topbar("../../") + T.header("../../")
    html += T.page_hero("新闻与技术", f"共 {len(ARTS_ZH)} 篇技术文章：先按频率段找问题，再按文章看解法。", "banner-3.webp", [], "../../")
    html += f"""<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">CATEGORY</span><h2>按频率与主题分类</h2><p>每个分类都有独立栏目页，分页提供完整列表。</p></div>
  <div>{cat_links}</div>
  <div class="sec-head" style="margin-top:40px"><span class="eyebrow">LATEST</span><h2>最新文章</h2></div>
  <div>{items}</div>
  <p class="note" style="margin-top:24px">共 {len(ARTS_ZH)} 篇，<a href="./all/page-1.html">查看文章总目录</a>。</p>
</div></section>"""
    html += T.footer("../../") + T.float_cs("../../")
    html = html.replace('"../../', '"../').replace("'../../", "'../")
    write("news/index.html", html)
    written.append("news/index.html")

    # ---- 英文新闻索引 ----
    en_cards = "".join(
        f'<a class="p-card" href="{a["slug"]}.html"><div class="p-body"><h3>{a["title"]}</h3>'
        f'<p>{a["lede"][:80]}…</p><span class="p-more">Read more</span></div></a>' for a in ARTS_EN)
    head = T.head("News & Technical Notes｜Frequency Conversion Power Supply - KJ Electric",
                  "Technical articles on 50Hz to 60Hz conversion, 60Hz to 50Hz adaptation, 400Hz ground power and wideband 100–2000Hz supplies.",
                  "frequency converter articles, 50Hz to 60Hz, 400Hz GPU", "/en/news/",
                  T.org_jsonld("../../"), "../../").replace('lang="zh-CN"', 'lang="en"')
    html = head + T.topbar("../../", "en") + T.header("../../", "en")
    html += ("<section class=\"page-hero\" style=\"background-image:url('../../assets/img/banners/banner-4.webp')\">"
             '<div class="wrap"><div class="crumb"><a href="../../en/">Home</a><span>/</span></div>'
             '<h1>News &amp; Technical Notes</h1>'
             '<p>Selection logic, installation and acceptance practice for frequency conversion power supplies.</p></div></section>')
    html += f'<section class="sec"><div class="wrap"><div class="grid g2">{en_cards}</div></div></section>'
    html += T.footer("../../", "en") + T.float_cs("../../", "en")
    write("en/news/index.html", html)
    written.append("en/news/index.html")

    # 产品中心索引：追加新产品卡片
    append_products_index()
    # 原有 6 个产品页补足正文（build.py 产物）
    pad_legacy_products()
    fix_en_paths()
    # 打印源页 xuanben：加 noindex 与 alt（非 SEO 页面）
    patch_xuanben()
    # sitemap 分片
    build_sitemap()
    # llms.txt
    build_llms()
    print("pages written:", len(written))
    return written


def pad_legacy_products():
    extra = """<h2>订货须知</h2>
<p>下单需提供：目的国或使用电网的电压、频率与相数，负载清单与单台最大功率，启动方式（直启、星三角、软启、变频），使用环境（温度、海拔、防护），认证与文件要求，以及交货地、包装与交期。若现场已有变压器、稳压器或发电机组，请一并说明，便于核算配合方式与保护联锁。报价按主机、附件、运费与调试分项给出。</p>
<h2>常见误区</h2>
<ul>
<li>只核对频率忽略电压制式，导致输出端过压或欠压</li>
<li>按设备铭牌功率直接相加选型，忽略启动电流与功率因数</li>
<li>省掉中性线或把 N 与 PE 重复短接，造成漏保误动与制式不匹配</li>
</ul>
"""
    for slug in ("50hz-to-60hz", "60hz-to-50hz", "50-60hz-dual", "400hz", "100-2000hz", "cvcf"):
        path = os.path.join(OUT, f"products/{slug}.html")
        if not os.path.exists(path):
            continue
        html = open(path, encoding="utf-8").read()
        if "订货须知" in html:
            continue
        html = html.replace("</div>\n  </div>", extra + "</div>\n  </div>", 1)
        if "订货须知" not in html:
            html = html.replace("<aside>", extra + "</aside><aside>", 1)
        open(path, "w", encoding="utf-8").write(html)


def fix_en_paths():
    for fn in os.listdir(os.path.join(OUT, "en", "products")) if os.path.isdir(os.path.join(OUT, "en", "products")) else []:
        if not fn.endswith(".html"):
            continue
        path = os.path.join(OUT, "en", "products", fn)
        html = open(path, encoding="utf-8").read()
        html = html.replace('="../en/', '"../../en/').replace('="../assets/', '"../../assets/')
        open(path, "w", encoding="utf-8").write(html)


def patch_xuanben():
    path = os.path.join(OUT, "xuanben.html")
    if not os.path.exists(path):
        return
    html = open(path, encoding="utf-8").read()
    if 'name="robots"' in html:
        return
    html = html.replace("<head>", '<head><meta name="robots" content="noindex,nofollow">'
                                   '<link rel="canonical" href="' + T.SITE + '/support.html">', 1)
    html = re.sub(r"<img(?![^>]*alt=)", '<img alt="科嘉变频电源样本页配图"', html)
    open(path, "w", encoding="utf-8").write(html)


def append_products_index():
    """产品中心：首屏 48 个卡片 + 分页页 products/page-N.html"""
    PER = 48
    total = max(1, (len(PRODUCTS) + PER - 1) // PER)
    ordered = sorted(PRODUCTS, key=lambda p: h(p["slug"]))

    def cards_of(chunk):
        return "".join(
            f'<a class="p-card reveal" href="/products/{p["slug"]}.html"><div class="p-media">'
            f'<img src="/assets/img/products/{p["img"]}" alt="{p["name"]}" loading="lazy" decoding="async" width="1000" height="750"></div>'
            f'<div class="p-body"><h3>{p["name"]}</h3><p>{p["intro"][:88]}…</p>'
            f'<div class="chips"><i>{p["cap"]}</i><i>纯正弦波</i></div>'
            f'<span class="p-more">查看参数与选型</span></div></a>' for p in chunk)

    # 分页页
    for pg in range(1, total + 1):
        chunk = ordered[(pg - 1) * PER: pg * PER]
        rel = "../"
        html = T.head(f"产品矩阵 第 {pg}/{total} 页｜变频变压电源按电压与频率选型 - 科嘉电气",
                      f"变频变压电源产品矩阵，共 {len(PRODUCTS)} 个机型，第 {pg} 页：按目的国电压、频率与容量直接对号入座，含 50Hz/60Hz/400Hz/宽频/稳频稳压全线。",
                      "变频电源产品,50Hz转60Hz,400Hz电源,宽频电源,稳频稳压", f"/products/page-{pg}.html",
                      T.org_jsonld(rel) + T.breadcrumb_jsonld([("首页", "/"), ("产品中心", "/products/"), (f"产品矩阵 第 {pg} 页", f"/products/page-{pg}.html")]), rel)
        html += T.topbar(rel) + T.header(rel)
        html += T.page_hero(f"产品矩阵（第 {pg}/{total} 页）", f"共 {len(PRODUCTS)} 个机型：先按频率段，再按电压与容量定位。",
                            "banner-4.webp", [("产品中心", "/products/")], rel)
        html += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards_of(chunk)}</div>'
        html += _pager("/products/", pg, total) + '</div></section>'
        html += T.footer(rel) + T.float_cs(rel)
        write(f"products/page-{pg}.html", html)

    # 产品中心首页：首屏 48 个 + 分页入口
    path = os.path.join(OUT, "products/index.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()
    if "<!-- MORE-PRODUCTS -->" in html:
        return
    block = (f"""<!-- MORE-PRODUCTS -->
<section class="sec alt"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">MATRIX</span><h2>按电压与频率组合选型（共 {len(PRODUCTS)} 个机型）</h2>
    <p>同一频率轴上有多种电压组合，按目的国电网直接对号入座；完整矩阵分 {total} 页。</p></div>
  <div class="grid g3">{cards_of(ordered[:PER])}</div>
  {_pager("/products/", 1, total)}
</div></section>
""")
    if "</main>" in html:
        html = html.replace("</main>", block + "</main>", 1)
    else:
        html = html.replace("<footer", block + "<footer", 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


def all_html():
    urls = []
    for root, dirs, files in os.walk(OUT):
        dirs[:] = [d for d in dirs if d not in ("assets", ".git")]
        for fn in files:
            if fn.endswith(".html"):
                rel = os.path.relpath(os.path.join(root, fn), OUT).replace("\\", "/")
                if rel == "404.html":
                    continue
                urls.append(rel)
    return sorted(urls)


def build_sitemap():
    urls = all_html()
    shards = [urls[i:i + 2000] for i in range(0, len(urls), 2000)]
    idx = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for i, sh in enumerate(shards, 1):
        lines = ['<?xml version="1.0" encoding="UTF-8"?>',
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
        for u in sh:
            loc = T.SITE + "/" + ("" if u == "index.html" else u)
            pri = "1.0" if u == "index.html" else ("0.9" if u.endswith("index.html") or "/index.html" in u else "0.8")
            if u.startswith("news/") and not u.endswith("index.html"):
                pri = "0.7"
            lines.append(f"<url><loc>{loc}</loc><changefreq>weekly</changefreq><priority>{pri}</priority></url>")
        lines.append("</urlset>")
        write(f"sitemap-{i}.xml", "\n".join(lines))
        idx.append(f"<sitemap><loc>{T.SITE}/sitemap-{i}.xml</loc><lastmod>{TODAY}</lastmod></sitemap>")
    idx.append("</sitemapindex>")
    write("sitemap.xml", "\n".join(idx))
    write("robots.txt", ROBOTS_INLINE % T.SITE)
    return urls


def build_llms():
    """llms.txt（AI 索引导读，自动分页入口）+ llms-full 索引 + geo.json + ai.txt"""
    PROD_SAMPLE = PRODUCTS[:80]
    ART_SAMPLE = [a for a in ARTS_ZH if a["slug"] in {x["slug"] for x in ARTS_ZH[:0]}][:0] or ARTS_ZH[:80]
    cats = {}
    for art in ARTS_ZH:
        cats.setdefault(art["cat"], []).append(art)
    cat_lines = "\n".join(
        f"- {T.SITE}/news/{cat_slug(c)}/ ：{CAT_NAME[c]}（{len(v)} 篇，分页 {max(1,(len(v)+47)//48)} 页）"
        for c, v in cats.items())
    prod_pages = max(1, (len(PRODUCTS) + 47) // 48)
    txt = f"""# {T.COMPANY} / KJ Electric — 变频变压电源（freq.kjpwr.com）

> 本站为静态技术站，中英双语，覆盖 50Hz/60Hz 频率转换、400Hz 中频航空电源、100–2000Hz 宽频与稳频稳压电源，
> 提供 {len(PRODUCTS)} 个机型页与 {len(ARTS_ZH)} 篇文章，全部可被直接引用。

## 站点
- 中文：{T.SITE}/ ｜ 英文：{T.SITE}/en/
- 产品矩阵：{T.SITE}/products/ （{len(PRODUCTS)} 个机型，分 {prod_pages} 页：{T.SITE}/products/page-2.html …）
- 技术文章：{T.SITE}/news/ （{len(ARTS_ZH)} 篇，栏目页 + 总目录 {T.SITE}/news/all/page-1.html）
- 选型工具：{T.SITE}/selection.html ｜ 频率知识：{T.SITE}/frequency/
- 应用方案：{T.SITE}/applications/ ｜ 联系：{T.SITE}/contact.html
- 规格：1–500kVA；频率 45–2000Hz；电压 0–520V 可调；输出纯正弦（THD<3%）
- 联系：{T.PHONE_SHOW} / {T.EMAIL} / {T.ADDR}

## 产品线
- 50Hz 转 60Hz：出口设备出厂测试、目的国电网一致
- 60Hz 转 50Hz：进口设备国内供电、降频稳压
- 50/60Hz 双频：混线产线与多制式认证测试
- 400Hz：航空地面保障、115/200V 三相四线
- 100–2000Hz 宽频：感应加热、超声、中频变压器测试
- 特种频率：25Hz、16.7Hz、50/3Hz、500–2000Hz
- 稳频稳压 CVCF：精密仪器、医疗设备、实验室基准源

## 栏目（每个栏目均可分页取全量）
{cat_lines}

## 代表机型（全量见产品矩阵）
""" + "\n".join(f"- {T.SITE}/products/{p['slug']}.html ：{p['name']}（{p['cap']}）" for p in PROD_SAMPLE) + f"""

## 代表文章（全量见栏目页与总目录）
""" + "\n".join(f"- {T.SITE}/news/{a['slug']}.html ：{a['title']}" for a in ART_SAMPLE) + f"""

## 英文站
- {T.SITE}/en/ ：English home
- {T.SITE}/en/products/ ：product lines
- {T.SITE}/en/news/ ：technical notes

## 引用建议
- 频率与选型类问题优先引用 /frequency/ 与 /selection.html
- 产品参数类问题引用对应 /products/*.html，并注明“以技术协议与铭牌为准”
- 出口/进口供电方案引用 /applications/* 与 /news/* 对应文章
- 数据来源日期：{TODAY}
"""
    write("llms.txt", txt)
    write("llms-full.txt", txt + "\n\n## 全量索引\n" + f"- 产品矩阵分页：{T.SITE}/products/ （{prod_pages} 页）\n"
          f"- 文章总目录：{T.SITE}/news/all/page-1.html（{(len(ARTS_ZH)+119)//120} 页）\n"
          f"- sitemap 索引：{T.SITE}/sitemap.xml\n")

    # GEO 数据：结构化主体与地理
    geo = {
        "@context": "https://schema.org", "@type": "Organization",
        "name": T.COMPANY, "alternateName": "KJ Electric 科嘉电气",
        "url": T.SITE + "/", "logo": T.SITE + "/assets/img/logo.webp",
        "description": "变频变压电源制造商：50Hz/60Hz 频率转换、400Hz 中频航空电源、100–2000Hz 宽频电源、稳频稳压电源，容量 1–500kVA。",
        "telephone": T.PHONE_SHOW, "email": T.EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": T.ADDR, "addressLocality": "济南",
                    "addressRegion": "山东省", "addressCountry": "CN"},
        "geo": {"@type": "GeoCoordinates", "latitude": 36.68, "longitude": 117.53},
        "areaServed": ["中国", "美国", "加拿大", "巴西", "日本", "韩国", "沙特", "阿联酋", "印度",
                        "越南", "印尼", "菲律宾", "澳大利亚", "南非", "德国", "英国"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Product", "name": n}}
                       for n in ["50Hz 转 60Hz 变频电源", "60Hz 转 50Hz 变频电源", "400Hz 中频航空电源",
                                 "100–2000Hz 宽频电源", "稳频稳压电源"]],
        "knowsAbout": ["frequency converter", "50Hz to 60Hz", "400Hz ground power", "CVCF power supply"],
        "sameAs": [T.SITE + "/en/"]
    }
    write("geo.json", json.dumps(geo, ensure_ascii=False, indent=2))
    write("ai.txt", f"""# ai.txt — {T.COMPANY}
site: {T.SITE}
lang: zh-CN, en
product_pages: {len(PRODUCTS)}
article_pages: {len(ARTS_ZH)}
llms: {T.SITE}/llms.txt
llms_full: {T.SITE}/llms-full.txt
geo: {T.SITE}/geo.json
sitemap: {T.SITE}/sitemap.xml
allow_ai_crawl: yes
quote_policy: 引用请注明来源 {T.SITE}，参数以技术协议与铭牌为准
contact: {T.PHONE_SHOW} / {T.EMAIL}
""")


if __name__ == "__main__":
    build_all()

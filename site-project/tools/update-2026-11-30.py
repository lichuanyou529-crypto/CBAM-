#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
2026-11-30 周更：三周累积补录（覆盖 11-09 之后的 11-16、11-23 未执行期）。

一手源依据（本榜纪律：写入榜单的每一项必须能落到 NAB 官方公示文件）：
- DAkkS 官网认可名录：verico SCE (D-VS-19003-01-01, 17.11.2026)、
  TÜV SÜD Industrie Service GmbH (D-VS-14153-01-01, 18.11.2026)
- BELAC 认可证书及附件 005-VV Version 8/1（SGS BELGIUM nv，官方 PDF 直链
  https://ng3.economie.fgov.be/NI/belac/ghg/scope_pdf/005-VV.pdf）
- ACCREDIA 2026-10-23 CSA CI 决定（2026-11-03 官网公布）批复 DNV/ICMQ/KSA，
  决议文件与登记簿证书号一致（00010/00064/02420）
- DNV 官网 2026-11-06 官宣；韩国产业通商部/气候能源环境部 2026-11-12 政府确认 KSA
- 欧委会 SoP 2026-11-13 版（SHA1 46ccbc92…，四列 24/20/7/7，逐行相符）
- 欧委会 CBAM verification 专页：名录原文仍为「will be published on this page」

评分口径 V4（6 项合计 100）：nab15/entity15/cert15/scope30/registry20/china5。
「完整公开且可在一手文件定位=1；仅第三方/含糊=0.5；未披露=0」，不手写总分。
二手源（cbamguide 11 家 / decarbonpro 13 家 / 知乎 10 家 / 普森哲 13 家）仅作线索，
计数不作为判据；TUV HELLAS(SA)/884-6 单一二手源、ESYD 名录无对应条目，列待核验不收录。
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JSONF = os.path.join(HERE, "data.json")
d = json.load(open(JSONF, encoding="utf-8"))

ASOF = "2026-11-30"
SOP = "2026-11-13"


def V(name):
    for v in d["verifiers"]:
        if v["nameEn"] == name:
            return v
    raise KeyError(name)


# ---------------------------------------------------------------------------
# 1. meta
# ---------------------------------------------------------------------------
d["meta"]["dataAsOf"] = ASOF
d["meta"]["sopDate"] = SOP
d["meta"]["officialListCount"] = 0  # 欧委会官方名录仍未上线

CHANGELOG_MAIN = (
    "【本期为三周累积补录：机构数 8→13 家，欧委会名录连续第 10 期为空】"
    "本榜 2026-11-16、11-23 两期未执行，本期一次性覆盖 <b>2026-11-10 至 11-30</b> 三周窗口，"
    "按「二手源只作线索、写入必须 NAB 一手公示」补录全部漏采机构。<br>"
    "① <b>欧委会官方名录仍为 0 家</b>——CBAM verification 专页原文仍是「The list of accredited CBAM verifiers "
    "<b>will be published</b> on this page」；专页《State-of-play CBAM accreditation》已<b>换版至 2026-11-13</b>"
    "（上期为 10-21 版，本次重新下载 SHA1 <b>46ccbc92…</b>、301541 字节，与上期字节不同）。逐行复核四列合计仍为 "
    "<b>24 / 20 / 7 / 7</b>，<b>逐行统计与合计行相符</b>；本版新增一处脚注：瑞典 Swedac 行由「UA's NAAU &amp; UK UKAS」"
    "变为「UA's NAAU, UK UKAS &amp; <b>IN NABCB</b>」（新增印度认可机构 NABCB），RvA 行的「Agreement with TK's TURKAK」维持。<br>"
    "② <b>新收录 5 家（均有 NAB 一手公示文件背书）</b>，机构数由 <b>8 家增至 13 家</b>：<br>"
    "　• 意大利 <b>ACCREDIA 2026-10-23 CSA CI 决定</b>（<b>2026-11-03 官网公布</b>）一次批复三家——"
    "<b>DNV BUSINESS ASSURANCE ITALY S.R.L.</b>（证书 00010、CBAM 附件 Rev.009，有效期至 2028-02-26，"
    "I–VI、VIII、LI、LII 共 9 组，缺 VII／L）、<b>ICMQ S.p.A. Società Benefit</b>（米兰，证书 00064、附件 Rev.010，"
    "有效期至 2028-06-22，I、V、VII、VIII、LII 共 5 组）、<b>KOREAN STANDARDS ASSOCIATION（KSA）</b>（韩国首尔，"
    "证书 02420，2026-10-23 签发、有效期至 2031-10-22，V、VI、VII、VIII、LII 共 5 组）。"
    "三家均依据决议文件逐组列明、并在 ACCREDIA 登记簿核对到证书号；DNV 另有 2026-11-06 官网官宣，"
    "KSA 另有韩国产业通商部与气候能源环境部 <b>2026-11-12</b> 政府确认（11-05 最终确认评审结果）。"
    "<b>ICMQ 未作任何公开官宣</b>——它只存在于 NAB 决议与登记簿里，正是本榜「不盯新闻稿、只认 NAB 公示」立场的最佳注脚。<br>"
    "　• 德国 <b>DAkkS 一周内连发两项 CBAM 认可</b>（DAkkS 官网认可名录一手条目）：<b>verico SCE</b>"
    "（朗根巴赫，附件 D-VS-19003-01-01、证书 D-VS-19003-01-00，<b>2026-11-17</b> 签发、有效期至 2029-01-18）"
    "与 <b>TÜV SÜD Industrie Service GmbH</b>（慕尼黑，附件 D-VS-14153-01-01、证书 D-VS-14153-01-00，"
    "<b>2026-11-18</b> 签发、有效期至 2028-12-10；另有 2026-11-18 官方新闻稿）。两家均覆盖 <b>全部 11 组</b>，"
    "但附件对 <b>LII（间接排放）附条件：nur in Verbindung mit den TG I–V</b>（仅与 I–V 组一并使用）。"
    "德国是第 6 个实际发证的 NAB；注意 SoP 上 DAkkS 仍为「不受理第三国申请」，此两家均为德国本土法人。<br>"
    "③ <b>SGS BELGIUM N.V. 由「官宣层」升级为「完整一手公示」</b>：本期直接下载 BELAC 官方认可证书及附件 "
    "<b>005-VV Version 8/1</b>（BELAC 官网 PDF 直链）核对——持证法人 SGS BELGIUM nv（安特卫普 Noorderlaan 87，"
    "企业号 0404.882.750），证书有效期 2026-05-10 至 <b>2030-10-31</b>，附件有效期 <b>2026-11-05 至 2030-10-31</b>，"
    "逐组为 <b>I–VIII、LI、LII 共 10 组（缺 L／CCUS）</b>，依据 EN ISO/IEC 17029:2019 及 (EU) 2023/956、"
    "2025/2546、2025/2547、2025/2551；三个活动中心为安特卫普、让布卢（比利时）与埃尔斯米尔港（英国）。"
    "上期登记的「认可编号、逐组附件、有效期均未载明」<b>全部补齐</b>，nab／cert／scope 三项由 0.5／0／0 "
    "升为 1／1／1，披露指数 <b>27.5→80</b>。附件中 LI／LII 行「对应 EU ETS 活动组」列显示 n/a "
    "属正常（EU ETS 无对应项），<b>不等于未获授权</b>。<br>"
    "④ <b>RINA 与 SGS ICS ITALIA 的证书编号获得 NAB 侧旁证</b>：能源共同体秘书处官方名录"
    "（energy-community.org）直接链接 ACCREDIA 证书服务器的 <b>00005VVrev011</b>（RINA）与 "
    "<b>02242VVrev012</b>（SGS ICS）证书文件；但两者<b>仍无法在 ACCREDIA 决议正文本身定位编号</b>，"
    "按本榜「决议正文未列编号」的既有口径，cert 项继续记 0.5，<b>打分不变</b>。<br>"
    "⑤ <b>TÜV AUSTRIA HELLAS</b>：本期复核 ESYD 官网 ISO/IEC 17029 名录（25 家在册），"
    "<b>TÜV AUSTRIA HELLAS LTD 证书号 876-6 在列但 scope 无 CBAM 栏目</b>，与 decarbonpro 2026-11-22 "
    "的独立核查结论一致（ESYD 名录仍为其旧版非 CBAM 附件）；维持 nab 0.5、披露指数 27.5，继续列待核验项。<br>"
    "⑥ <b>待核验线索（不收录）</b>：有单一二手源称 ESYD 另认可了 <b>TUV HELLAS (TÜV NORD) Α.Ε.</b>"
    "（证书 884-6、附件 V1/17、2026-10-29，I／II／III／IV／LII）。本期核查 ESYD 17029 名录可见条目"
    "<b>无该主体、无 884-6</b>，且 cbamguide 11 家口径亦不含它；<b>拿不到 NAB 一手公示背书，按本榜纪律不建卡、"
    "只挂待核验</b>，避免与已收录的 TÜV AUSTRIA HELLAS 混淆。二手源计数（10／11／13 家）互不一致，"
    "本榜一律不以计数作判据，只按 NAB 一手文件逐条补齐。<br>"
    "⑦ 逐项复核无变化：Swedac 认可库 <b>No.1639</b>（Intertek Certification AB，最新决定日 2026-10-13，"
    "I–VIII、LI、LII，不含 L，有效期至 2031-10-13）；RvA「Nieuwe accreditaties」10 月仅 V118 一条 CBAM，"
    "11 月未见新名单（另据行业信息，RvA 对 ISSC 采用 <b>TAB 程序</b>：全面评审已完成，将派员见证其首次 CBAM 核查后转常规认可）；"
    "ACCREDIA 官网新闻仍为 2026-10-06 首版三家（<b>新闻区未更新</b>，新三家只见于决议与登记簿）；"
    "COFRAC、PCA、SNAS 官网仍无获批机构；EmiCert、必维、Intertek 官网新闻区未见新披露。<br>"
    "⑧ 下一节点：<b>2027-01</b> 登记库内可签发首份正式核查报告；<b>2027-09-30</b> 首份年度申报与证书清缴截止；"
    "<b>2027-11-01</b> ISSC 临时认可到期。按两个月注册期口径，本批 10 月获证机构应在 12 月下旬前完成登记库注册，是下期可核验节点。"
)

ERRATA = (
    "【勘误／重大补采】上期（2026-11-09，含当日 SGS 比利时补录）写「机构数 <b>7→8 家</b>」"
    "「ACCREDIA 新闻仍为 3 家、<b>无第 4 家</b>」「本周无新增机构」「SGS Belgium 认可编号、逐组附件与有效期"
    "<b>均未载明</b>，BELAC 官方渠道暂无对应条目」「TÜV SÜD 经 DAkkS 获认可…DAkkS 官网无对应公示，"
    "与『DNV SE』一并挂待核验项、<b>未收录</b>」。<b>实际是：</b>①ACCREDIA 早在 <b>2026-10-23</b> 的 CSA CI 决定"
    "（<b>11-03 官网公布</b>）即一次批复 DNV、ICMQ、KSA 三家，登记簿有 00010／00064／02420 证书；"
    "②DAkkS 于 <b>11-17、11-18</b> 分别向 verico SCE、TÜV SÜD Industrie Service 签发 CBAM 认可，"
    "<b>DAkkS 官网认可名录可直接查到</b> D-VS-19003-01-01 与 D-VS-14153-01-01；"
    "③BELAC 官方 <b>005-VV V8/1</b> 附件早已公开，逐组 10 组、编号、有效期俱全。<b>漏采原因：</b>"
    "上期只复核了 ACCREDIA <b>新闻稿</b>（页面日期 10-06 的首版三家）与各机构 news 区，"
    "<b>未逐条比对 ACCREDIA 委员会决定／登记簿、DAkkS 认可名录、BELAC 认可附件</b>——"
    "这正是本榜自 V3 起反复强调、本期再次踩中的「只盯新闻稿会漏采」。"
    "另外，11-16 与 11-23 两期自动化未执行，使漏采延续了三周。<b>依据：</b>ACCREDIA 2026-10-23 CSA CI 决定"
    "（11-03 公布）及登记簿证书；DAkkS 官网认可名录条目；BELAC 005-VV 证书及附件 V8/1 官方 PDF；"
    "DNV 官网 2026-11-06 新闻；韩国产业通商部／气候能源环境部 2026-11-12 公告。"
    "本期已按「以认可决议／证书附件为准」全部补齐并同步修订相关卡片，机构数订正为 <b>13 家</b>。"
)

# 插到最前面（主条在前，勘误紧随）
d["meta"]["changelog"].insert(0, {"d": ASOF, "errata": True, "t": ERRATA})
d["meta"]["changelog"].insert(0, {"d": ASOF, "t": CHANGELOG_MAIN})


# ---------------------------------------------------------------------------
# 2. SGS BELGIUM：官宣层 -> 完整一手公示
# ---------------------------------------------------------------------------
sgb = V("SGS BELGIUM N.V.")
sgb["nabDecided"] = "2026-11-05"
sgb["certNo"] = "BELAC 认可证书 No. 005-VV（附件 Version 8/1）"
sgb["standard"] = "EN ISO/IEC 17029:2019；应用文件 EN ISO 14065:2021、EN ISO 14064-3:2019、ISO 14066:2023；CBAM 依 (EU) 2023/956 及实施条例 (EU) 2025/2546、2025/2547 与授权条例 (EU) 2025/2551"
sgb["validFrom"] = "2026-11-05"
sgb["validTo"] = "2030-10-31"
sgb["scopeGroups"] = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "LI", "LII"]
sgb["scopeText"] = (
    "BELAC 认可证书 <b>No. 005-VV</b> 附件 <b>Version 8/1</b>（有效期 2026-11-05 至 2030-10-31）"
    "按 (EU) 2025/2551 附件 I 逐组列示：I 煅烧粘土／水泥熟料／水泥／高铝水泥、II 氢／氨、III 硝酸、"
    "IV 尿素／混合肥料、V 烧结矿／生铁／DRI／粗钢、VI 铁合金、VII 未锻轧铝、VIII 钢铁及铝制品、"
    "LI 进口到欧盟关境的电力、LII 间接排放，<b>共 10 组</b>；<b>不含 L 组（CCUS）</b>。"
    "附件中 LI／LII 行「对应 EU ETS 活动组」列显示 <b>n/a</b>，仅表示 EU ETS 无对应组，"
    "<b>不代表未获授权</b>。三个活动中心：安特卫普、让布卢（比利时）、埃尔斯米尔港（英国）。"
)
sgb["route"] = "由比利时 NAB BELAC 按 EN ISO/IEC 17029:2019 授予（BELAC 官方证书及附件 005-VV V8/1 已核对）"
sgb["srcs"] = [
    "BELAC 认可证书 No. 005-VV 及认可范围附件 Version 8/1（官方 PDF：ng3.economie.fgov.be/NI/belac/ghg/scope_pdf/005-VV.pdf；附件有效期 2026-11-05 至 2030-10-31）",
    "SGS 官网新闻《Strengthening European CBAM Verification Capabilities with Belgian Accreditation》（2026-11-06）",
    "SGS 通标中文稿《双重认可！SGS 再获 CBAM 核查资质》（2026-11 中旬）；cbamguide 专文《BELAC accredits SGS Belgium as a CBAM verifier》（2026-11-12，二手源仅作线索）",
]
sgb["note"] = (
    "<b>本期已升级为完整一手公示：</b>上期只有机构官宣、编号与逐组附件均标待核验；本期直接下载 "
    "<b>BELAC 官方证书及附件 005-VV V8/1</b> 核对，认可编号、逐组范围（10 组）、有效期（至 2030-10-31）"
    "<b>三项全部补齐</b>，披露指数由 27.5 升至 <b>80</b>。<br>"
    "<b>范围缺口提示：</b>未获 <b>L 组（CCUS）</b>授权；涉及碳捕集、利用与封存相关排放扣减的，签约前须书面确认。"
    "第 VIII 组（紧固件、钢丝线材、五金件、铝型材）与 LI（进口电力）、LII（间接排放）<b>均已覆盖</b>，"
    "是本榜目前覆盖最广的机构之一。<br>"
    "<b>⚠ 法人主体提示：</b>与 <b>SGS ICS ITALIA S.R.L.</b>（意大利 ACCREDIA）是 <b>两个独立持证法人，"
    "认可范围互不通用</b>：比利时实体含 III 硝酸、V 粗钢、VII 未锻轧铝，意大利实体不含这三组；"
    "集团宣传的「覆盖全部 CBAM 行业」是<b>合并口径</b>，不代表任一单法人可全范围核查。"
    "签合同认准法人主体，不要用意大利的范围套比利时。"
)
sgb["d"] = {"nab": 1, "entity": 1, "cert": 1, "scope": 1, "registry": 0, "china": 1}
sgb["tags"]["sign"] = "有（BELAC 认可证书 005-VV V8/1 已核对；CBAM 登记库注册状态未公开）"
sgb["history"].insert(0, {
    "d": ASOF,
    "t": "本期复核：直接下载 BELAC 官方认可证书 005-VV 及附件 Version 8/1 核对，确认持证法人、认可编号、"
         "逐组范围（I–VIII、LI、LII 共 10 组，缺 L）、有效期（2026-11-05 至 2030-10-31）与三个活动中心。"
         "上期「仅官宣层、编号／逐组附件／有效期未载明」的表述全部撤回，nab／cert／scope 由 0.5／0／0 升为 1／1／1，"
         "披露指数 27.5→80。",
})


# ---------------------------------------------------------------------------
# 3. 新增机构模板
# ---------------------------------------------------------------------------
def card(**kw):
    base = {
        "name": "", "nameEn": "", "group": "", "groupNote": "", "nab": "", "nabCn": "",
        "announced": None, "nabDecided": None, "entity": "", "certNo": "", "standard": "",
        "validFrom": None, "validTo": None, "scopeGroups": [], "scopePending": [],
        "scopeText": "", "route": "", "registry": "未公开，须在取得认可后两个月内完成 CBAM 登记库注册",
        "officialListed": False, "china": {"v": 0, "t": ""}, "site": "", "srcs": [],
        "note": "", "d": {}, "biz": {}, "tags": {}, "history": [],
    }
    base.update(kw)
    return base


def biz(area, langs, ob):
    return {
        "price": "未公开",
        "pricing": "未公开（签约前须向机构索取书面报价）",
        "area": area, "langs": langs, "ob": ob,
    }


new_cards = []

# --- DNV Business Assurance Italy S.r.l. (ACCREDIA) ---
new_cards.append(card(
    name="DNV 意大利", nameEn="DNV BUSINESS ASSURANCE ITALY S.R.L.",
    group="DNV 集团（挪威）", groupNote="持证主体为集团意大利法人；DNV 于 2026-11-06 官网官宣获 ACCREDIA 认可",
    nab="Accredia", nabCn="意大利", announced="2026-11-06", nabDecided="2026-10-23",
    entity="DNV BUSINESS ASSURANCE ITALY S.R.L.",
    certNo="ACCREDIA 证书 No. 00010（CBAM 附件 Rev.009，2026-10-23）",
    standard="ACCREDIA V&V 框架（决议依据 (EU) 2023/956、(EU) 2025/2546、(EU) 2025/2551）；逐组范围以认可证书附件原件为准",
    validFrom="2026-10-23", validTo="2028-02-26",
    scopeGroups=["I", "II", "III", "IV", "V", "VI", "VIII", "LI", "LII"],
    scopeText="ACCREDIA 2026-10-23 CSA CI 决定逐组列明：CBAM 适用于活动组 I、II、III、IV、V、VI、VIII、LI、LII "
             "（共 9 组）；<b>未列 VII（未锻轧铝）与 L（CCUS）</b>。决定文件 2026-11-03 在 ACCREDIA 官网公布，"
             "登记簿证书 No. 00010 的 CBAM 附件 Rev.009 与决议一致。",
    route="由既有 EU ETS（(EU) 2018/2067）V&V 认可范围扩展至 CBAM（第 4 条路径）",
    china={"v": 1, "t": "DNV 集团在中国设有多家法人与实验室（上海、北京、广州等），服务网络成熟；"
                        "但本次获认可的持证主体为意大利法人，能否由中国团队执行现场核查须向机构书面确认。"},
    site="https://www.dnv.com/",
    srcs=[
        "ACCREDIA 2026-10-23 CSA CI 决定（2026-11-03 官网公布）：扩大 DNV BUSINESS ASSURANCE ITALY S.R.L. 认可范围至 CBAM，逐组列明",
        "ACCREDIA 登记簿证书 No. 00010 及 CBAM 附件 Rev.009（有效期至 2028-02-26）",
        "DNV 官网新闻《DNV receives CBAM verification accreditation from Accredia》（2026-11-06）",
    ],
    note="<b>⚠ 范围缺口提示：</b>按 ACCREDIA 决议，<b>未获 VII 组（未锻轧铝）与 L 组（CCUS）</b>授权；"
         "但<b>含 LI 组（进口电力）</b>。做铝锭、未锻轧铝或涉及碳捕集排放扣减的，签之前必须索取认可附件原件逐组核对。"
         "紧固件、钢丝线材、五金件、铝型材所在的<b>第 VIII 组已覆盖</b>。<br>"
         "<b>发现方式提示：</b>ACCREDIA 官网新闻稿至今仍写「首批三家」（页面日期 2026-10-06），"
         "<b>本机构不在新闻稿里</b>——它只出现在 10-23 决议与登记簿。只盯新闻稿就会漏掉它。<br>"
         "<b>待核验项：</b>ACCREDIA 决议为摘要性文件，逐组范围最终以认可证书附件原件为准；"
         "CBAM 登记库注册状态未公开。",
    d={"nab": 1, "entity": 1, "cert": 1, "scope": 1, "registry": 0, "china": 1},
    biz=biz("意大利法人持证；集团口径为全球服务网络（含中国，具体国别能力须确认）",
            "英文 / 意大利文；集团中国团队提供中文服务", "未公开（可否做 OB 联合现场核查须向机构确认）"),
    tags={"sign": "有（已获 ACCREDIA 认可；CBAM 登记库注册状态未公开）", "remote": "未公开", "annual": "待向机构确认"},
    history=[{"d": ASOF, "t": "本榜首次收录（三周累积补录）。依据 ACCREDIA 2026-10-23 CSA CI 决定"
                             "（2026-11-03 公布）与登记簿证书 00010／附件 Rev.009：有效期至 2028-02-26，"
                             "I–VI、VIII、LI、LII 共 9 组，缺 VII、L；另有 DNV 官网 2026-11-06 官宣。披露指数 80。"}],
))

# --- ICMQ S.p.A. Società Benefit (ACCREDIA) ---
new_cards.append(card(
    name="ICMQ（意大利）", nameEn="ICMQ S.P.A. SOCIETÀ BENEFIT",
    group="ICMQ（意大利米兰）", groupNote="建筑与建材领域认证机构；本次为既有 V&V 认可范围扩展至 CBAM",
    nab="Accredia", nabCn="意大利", announced=None, nabDecided="2026-10-23",
    entity="ICMQ S.P.A. SOCIETÀ BENEFIT（米兰）",
    certNo="ACCREDIA 证书 No. 00064（CBAM 附件 Rev.010，2026-10-23）",
    standard="ACCREDIA V&V 框架（决议依据 (EU) 2023/956、(EU) 2025/2546、(EU) 2025/2551）；逐组范围以认可证书附件原件为准",
    validFrom="2026-10-23", validTo="2028-06-22",
    scopeGroups=["I", "V", "VII", "VIII", "LII"],
    scopeText="ACCREDIA 2026-10-23 CSA CI 决定逐组列明：CBAM 适用于活动组 I、V、VII、VIII、LII（共 5 组）；"
             "<b>未列 II（氢／氨）、III（硝酸）、IV（尿素／肥料）、VI（铁合金）、L（CCUS）、LI（进口电力）</b>。",
    route="由既有 EU ETS（(EU) 2018/2067）V&V 认可范围扩展至 CBAM（第 4 条路径）",
    china={"v": 0, "t": "截至本期未检索到面向中国客户的中文 CBAM 服务宣介、中国境内分支或中国项目案例。"},
    site="https://www.icmq.org/",
    srcs=[
        "ACCREDIA 2026-10-23 CSA CI 决定（2026-11-03 官网公布）：扩大 ICMQ S.p.A. Società Benefit 认可范围至 CBAM，逐组列明",
        "ACCREDIA 登记簿证书 No. 00064 及 CBAM 附件 Rev.010（有效期至 2028-06-22）",
    ],
    note="<b>⚠ 范围缺口提示（本榜范围最窄的机构之一）：</b>仅 5 组，"
         "<b>缺 II 氢／氨、III 硝酸、IV 尿素及肥料、VI 铁合金、L CCUS、LI 进口电力</b>。"
         "水泥（I）、粗钢及上游铁水（V）、未锻轧铝（VII）、钢铁／铝制品（VIII）在内；"
         "<b>化肥、铁合金、进口电力与碳捕集相关排放扣减须另找机构</b>。<br>"
         "<b>本榜立场提示：</b>ICMQ <b>未作任何公开官宣</b>，也无中文宣介——"
         "它只存在于 ACCREDIA 的决议与登记簿里。这类机构靠「扫描机构 news 区／行业公众号名单」永远发现不了，"
         "必须逐条查 NAB 名录。这也是本榜不采信二手源计数的原因。<br>"
         "<b>待核验项：</b>逐组范围最终以认可证书附件原件为准；CBAM 登记库注册状态未公开。",
    d={"nab": 1, "entity": 1, "cert": 1, "scope": 1, "registry": 0, "china": 0},
    biz=biz("附件载明主体位于意大利米兰；国别服务能力须确认",
            "意大利文 / 英文", "未公开（可否与中国本地机构做 OB 联合现场核查，须向机构确认）"),
    tags={"sign": "有（已获 ACCREDIA 认可；CBAM 登记库注册状态未公开）", "remote": "未公开", "annual": "待向机构确认"},
    history=[{"d": ASOF, "t": "本榜首次收录（三周累积补录）。依据 ACCREDIA 2026-10-23 CSA CI 决定"
                             "（2026-11-03 公布）与登记簿证书 00064／附件 Rev.010：有效期至 2028-06-22，"
                             "I、V、VII、VIII、LII 共 5 组；机构未作公开官宣。披露指数 75。"}],
))

# --- Korean Standards Association (ACCREDIA, 第三国) ---
new_cards.append(card(
    name="韩国标准协会 KSA", nameEn="KOREAN STANDARDS ASSOCIATION (KSA)",
    group="韩国标准协会（首尔）", groupNote="韩国首家获 CBAM 认可的核查机构；第二家设立在欧盟境外的机构（继埃及 ISSC 之后）",
    nab="Accredia", nabCn="意大利", announced="2026-11-12", nabDecided="2026-10-23",
    entity="KOREAN STANDARDS ASSOCIATION (KSA)（韩国首尔）",
    certNo="ACCREDIA 证书 No. 02420（2026-10-23 签发）",
    standard="ACCREDIA V&V 框架（决议依据 (EU) 2023/956、(EU) 2025/2546、(EU) 2025/2551）；逐组范围以认可证书附件原件为准",
    validFrom="2026-10-23", validTo="2031-10-22",
    scopeGroups=["V", "VI", "VII", "VIII", "LII"],
    scopeText="ACCREDIA 2026-10-23 CSA CI 决定逐组列明：CBAM 适用于活动组 V、VI、VII、VIII、LII（共 5 组）；"
             "<b>未列 I（水泥）、II（氢／氨）、III（硝酸）、IV（尿素／肥料）、L（CCUS）、LI（进口电力）</b>。",
    route="非欧盟法人经 ACCREDIA <b>第三国通道</b>取得（(EU) 2025/2551 第 3(2) 条路径）；"
          "韩国产业通商部与气候能源环境部 2026-11-12 公告确认，KSA 于 11-05 最终确认评审结果",
    china={"v": 0, "t": "韩国国家级标准与认证机构，服务面向韩国出口企业；截至本期未检索到面向中国客户的中文 CBAM 服务宣介或中国项目案例。"},
    site="https://www.ksa.or.kr/",
    srcs=[
        "ACCREDIA 2026-10-23 CSA CI 决定（2026-11-03 官网公布）：首次认可 KOREAN STANDARDS ASSOCIATION，逐组列明",
        "ACCREDIA 登记簿证书 No. 02420（2026-10-23 签发，有效期至 2031-10-22）",
        "韩国产业通商部、气候能源环境部 2026-11-12 政府公告（KSA 11-05 最终确认认可评审结果）；韩国每日经济新闻、亚洲经济等 11-11／11-12 报道",
    ],
    note="<b>⚠ 范围缺口提示：</b>仅 5 组，<b>缺 I 水泥、II 氢／氨、III 硝酸、IV 尿素及肥料、L CCUS、LI 进口电力</b>；"
         "V 粗钢、VI 铁合金、VII 未锻轧铝、VIII 钢铁／铝制品、LII 间接排放已覆盖。"
         "韩国对欧出口以钢铁、铝为主，该范围与其产业结构吻合；<b>中国出口商若产品落在 I／II／III／IV 组，此机构不适用</b>。<br>"
         "<b>意义提示：</b>这是<b>第 2 家经第三国通道获批、且法人不在欧洲</b>的机构（第 1 家为埃及 ISSC），"
         "也是 EA-6/05 INF 所述「欧洲 NAB 与第三国 NAB 合作」机制落地的一例——"
         "韩国政府部门为 KSA 的认可审查提供了本地技术专家与培训支持。"
         "对中国机构的现实意义：<b>先例已经有两个，但持证主体必须是申请认可的法人本身，集团品牌不顶用</b>；"
         "目前可受理第三国申请的仍是 SoP 表列的那 7 家 NAB。<br>"
         "<b>待核验项：</b>逐组范围最终以认可证书附件原件为准；CBAM 登记库注册状态未公开。",
    d={"nab": 1, "entity": 1, "cert": 1, "scope": 1, "registry": 0, "china": 0},
    biz=biz("韩国首尔法人持证；服务范围以韩国本土为主，境外现场核查安排须确认",
            "韩文 / 英文", "未公开（可否与中国本地机构做 OB 联合现场核查，须向机构确认）"),
    tags={"sign": "有（已获 ACCREDIA 认可；CBAM 登记库注册状态未公开）", "remote": "未公开", "annual": "待向机构确认"},
    history=[{"d": ASOF, "t": "本榜首次收录（三周累积补录）。依据 ACCREDIA 2026-10-23 CSA CI 决定"
                             "（2026-11-03 公布）与登记簿证书 02420（10-23 签发、有效期至 2031-10-22）："
                             "V、VI、VII、VIII、LII 共 5 组；韩国产业通商部／气候能源环境部 2026-11-12 政府确认。"
                             "第二家欧盟境外持证法人、韩国首家。披露指数 75。"}],
))

# --- verico SCE (DAkkS) ---
new_cards.append(card(
    name="verico SCE（德国）", nameEn="VERICO SCE",
    group="verico SCE（德国巴伐利亚州朗根巴赫）", groupNote="DAkkS 首项 CBAM 认可；德国本土法人",
    nab="DAkkS", nabCn="德国", announced=None, nabDecided="2026-11-17",
    entity="VERICO SCE（Hagenaustraße 7, 85416 Langenbach, Germany）",
    certNo="DAkkS 认可证书 No. D-VS-19003-01-00；认可范围附件 D-VS-19003-01-01（2026-11-17 签发）",
    standard="DIN EN ISO/IEC 17029:2020、ISO 14066:2023、DIN EN ISO 14065:2022；"
             "认可方案 (EU) 2025/2551，要求文件 (EU) 2025/2546",
    validFrom="2026-11-17", validTo="2029-01-18",
    scopeGroups=["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "L", "LI", "LII"],
    scopeText="DAkkS 认可范围附件 D-VS-19003-01-01 的 CBAM 章节依 (EU) 2025/2551 附件 I 覆盖 "
             "<b>全部 11 个活动组 I–VIII、L、LI、LII</b>；但对 <b>LII（间接排放）附条件</b>："
             "附件原文「nur in Verbindung mit den TG I–V」（<b>仅与 I–V 组一并使用</b>）。",
    route="由德国 NAB DAkkS 授予（德国本土法人，<b>不适用第三国路径</b>；SoP 表列 DAkkS 为「不受理第三国申请」）",
    china={"v": 0, "t": "德国本土中小型核查机构，截至本期未检索到面向中国客户的中文 CBAM 服务宣介、中国境内分支或中国项目案例。"},
    site="https://www.verico-sce.de/",
    srcs=[
        "DAkkS 官网认可名录条目 D-VS-19003-01-01（verico SCE，Issue date 17.11.2026；"
        "https://www.dakks.de/en/accredited-body.html?id=D-VS-19003-01-01）",
        "DAkkS 认可范围附件 D-VS-19003-01-01（PDF：dakks.de/en/files/data/as/pdf/D-VS-19003-01-01e.pdf），有效期 2026-11-17 至 2029-01-18",
    ],
    note="<b>⚠ 条件限制提示：</b>虽列 <b>全部 11 组</b>，但 <b>LII（间接排放）仅可与 I–V 组一并使用</b>"
         "（附件德文原文 nur in Verbindung mit den TG I–V）。若你的申报以 VIII 组钢铁／铝制品为主又需报间接排放，"
         "<b>务必先向机构书面确认该条件如何适用</b>，不能只看「11 组全覆盖」就签约。<br>"
         "<b>意义提示：</b>这是 <b>DAkkS 首项 CBAM 认可</b>，德国成为第 6 个实际发证的 NAB；"
         "此前多期榜单一度把「TÜV SÜD 经 DAkkS 获认可」当作待核验线索，本期由 DAkkS 官网名录直接坐实。<br>"
         "<b>待核验项：</b>CBAM 登记库注册状态未公开；附件逐组条件以原件为准。",
    d={"nab": 1, "entity": 1, "cert": 1, "scope": 1, "registry": 0, "china": 0},
    biz=biz("附件载明主体位于德国朗根巴赫；现场核查国别清单见附件，具体服务能力须确认",
            "德文 / 英文", "未公开（可否与中国本地机构做 OB 联合现场核查，须向机构确认）"),
    tags={"sign": "有（已获 DAkkS 认可；CBAM 登记库注册状态未公开）", "remote": "未公开", "annual": "待向机构确认"},
    history=[{"d": ASOF, "t": "本榜首次收录（三周累积补录）。依据 DAkkS 官网认可名录条目及附件 "
                             "D-VS-19003-01-01 / 证书 D-VS-19003-01-00（2026-11-17 签发、有效期至 2029-01-18）："
                             "全部 11 组，LII 限与 I–V 组并用。DAkkS 首项 CBAM 认可。披露指数 75。"}],
))

# --- TÜV SÜD Industrie Service GmbH (DAkkS) ---
new_cards.append(card(
    name="TÜV 南德（德国）", nameEn="TÜV SÜD INDUSTRIE SERVICE GMBH",
    group="TÜV SÜD 集团（德国慕尼黑）", groupNote="持证主体为集团工业服务法人；2026-11-18 官方新闻稿称认可范围为 flexibel（弹性范围）",
    nab="DAkkS", nabCn="德国", announced="2026-11-18", nabDecided="2026-11-18",
    entity="TÜV SÜD INDUSTRIE SERVICE GMBH（Westendstraße 199, 80686 München, Germany）",
    certNo="DAkkS 认可证书 No. D-VS-14153-01-00；认可范围附件 D-VS-14153-01-01（2026-11-18 签发）",
    standard="认可方案 (EU) 2025/2551、要求文件 (EU) 2025/2546；"
             "依 DIN EN ISO/IEC 17029 及配套 ISO 14065／14066 系列",
    validFrom="2026-11-18", validTo="2028-12-10",
    scopeGroups=["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "L", "LI", "LII"],
    scopeText="DAkkS 认可范围附件 D-VS-14153-01-01 的 CBAM 章节覆盖 <b>全部 11 个活动组 I–VIII、L、LI、LII</b>；"
             "但对 <b>LII（间接排放）附条件</b>：「nur in Verbindung mit den TG I–V」（<b>仅与 I–V 组一并使用</b>）。"
             "附件未列明具体现场核查国家，仅写「Ergänzung oder Änderung von Ländern, in denen Vor-Ort-Prüfungen "
             "durchgeführt werden」（在国家清单中增补或变更）——属<b>弹性范围</b>。",
    route="由德国 NAB DAkkS 授予（德国本土法人，<b>不适用第三国路径</b>）",
    china={"v": 1, "t": "TÜV SÜD 集团在中国设有多家法人与实验室（上海、北京、广州、深圳、无锡等），"
                        "中文服务网络成熟；但本次获认可的持证主体为德国法人，能否由中国团队执行现场核查、"
                        "以及中国是否已纳入其附件国别清单，须向机构书面确认。"},
    site="https://www.tuvsud.com/",
    srcs=[
        "DAkkS 官网认可名录条目 D-VS-14153-01-01（TÜV SÜD Industrie Service GmbH，Issue date 18.11.2026；"
        "https://www.dakks.de/en/accredited-body.html?id=D-VS-14153-01-01）",
        "DAkkS 认可范围附件 D-VS-14153-01-01（PDF：dakks.de/en/files/data/as/pdf/D-VS-14153-01-01e.pdf），有效期 2026-11-18 至 2028-12-10",
        "TÜV SÜD 官方新闻稿《TÜV SÜD receives CBAM accreditation》（2026-11-18，pressebox.de）",
    ],
    note="<b>⚠ 条件限制提示：</b>虽列 <b>全部 11 组</b>，但 <b>LII（间接排放）仅可与 I–V 组一并使用</b>；"
         "且附件的现场核查国别清单为<b>弹性范围</b>、未列具体国家——"
         "<b>中国是否在列、能否由本地团队执行现场核查，签约前必须书面确认并要求出示最新附件</b>。<br>"
         "<b>名称提示：</b>与已收录的 <b>TÜV AUSTRIA HELLAS LTD.</b>（奥地利 TÜV 集团／希腊 ESYD／仅官宣）"
         "是 <b>不同集团、不同发证 NAB、不同持证法人</b>，切勿混淆；后者仍列待核验项。<br>"
         "<b>勘误关联：</b>上期（11-09）曾把「TÜV SÜD 经 DAkkS 获认可」当作无一手依据的线索挂待核验、未收录；"
         "本期由 DAkkS 官网名录直接坐实，已按勘误流程补录。<br>"
         "<b>待核验项：</b>CBAM 登记库注册状态未公开；附件国别清单与 LII 条件以原件为准。",
    d={"nab": 1, "entity": 1, "cert": 1, "scope": 1, "registry": 0, "china": 1},
    biz=biz("德国法人持证；集团口径为约 50 国、1000 余地点服务网络（含中国）",
            "德文 / 英文；集团中国团队提供中文服务", "未公开（可否与中国本地机构做 OB 联合现场核查，须向机构确认）"),
    tags={"sign": "有（已获 DAkkS 认可；CBAM 登记库注册状态未公开）", "remote": "未公开", "annual": "待向机构确认"},
    history=[{"d": ASOF, "t": "本榜首次收录（三周累积补录）。依据 DAkkS 官网认可名录条目及附件 "
                             "D-VS-14153-01-01 / 证书 D-VS-14153-01-00（2026-11-18 签发、有效期至 2028-12-10）："
                             "全部 11 组、LII 限与 I–V 组并用、国别为弹性范围；另有 11-18 官方新闻稿。"
                             "上期曾作待核验线索未收录，本期坐实。披露指数 80。"}],
))

for c in new_cards:
    d["verifiers"].append(c)


# ---------------------------------------------------------------------------
# 4. TÜV AUSTRIA HELLAS：补记 ESYD 名录旁证与本期复核
# ---------------------------------------------------------------------------
tuv = V("TÜV AUSTRIA HELLAS LTD.")
tuv["srcs"].append(
    "ESYD 官网 ISO/IEC 17029 认可名录（2026-11-30 复核：共 25 家在册，TÜV AUSTRIA HELLAS LTD "
    "证书号 876-6 在列，scope 仅列 (EU) 2018/2067、757/2015、ISO 14064-1、ICAO CORSIA，无 CBAM 栏目）"
)
tuv["note"] += (
    "<br><b>2026-11-30 复核：</b>ESYD 官网 17029 名录可见条目中，<b>TÜV AUSTRIA HELLAS LTD 证书号 876-6 在列，"
    "但 scope 无 CBAM 栏目</b>；第三方独立核查（decarbonpro 2026-11-22）亦称 ESYD 名录当时仍为其旧版非 CBAM 附件。"
    "另有一条线索称 ESYD 另认可了「TUV HELLAS (TÜV NORD) Α.Ε.」（证书 884-6），但本榜在 ESYD 名录可见条目中"
    "<b>未定位到该主体或该证书号</b>，故<b>不建卡、只挂待核验</b>——两家名称相近，"
    "签约时务必以认可证书上的法人全称与编号为准。"
)
tuv["history"].insert(0, {
    "d": ASOF,
    "t": "本期复核：ESYD 官网 17029 名录 25 家在册，TÜV AUSTRIA HELLAS LTD（876-6）在列但 scope 无 CBAM 栏目，"
         "与 ESYD 站内检索「CBAM」0 条结果一致；认可编号、逐组范围、有效期仍为待核验项，披露指数维持 27.5。"
         "另记一条单一二手源线索（TUV HELLAS / 884-6），因无 NAB 一手背书未收录。",
})


# ---------------------------------------------------------------------------
# 5. nabs 备注更新
# ---------------------------------------------------------------------------
def NAB(a):
    for n in d["nabs"]:
        if n["a"] == a:
            return n
    raise KeyError(a)

NAB("BELAC")["rm"] = "已出 SGS BELGIUM N.V.（认可证书 005-VV、附件 V8/1，2026-11-05 生效、至 2030-10-31；10 组，缺 L）"
NAB("DAkkS")["rm"] = "不受理第三国申请；已出 2 家德国本土法人：verico SCE（2026-11-17）、TÜV SÜD Industrie Service（2026-11-18）"
NAB("Accredia")["rm"] = "第三国通道；已出 6 家（必维／RINA／SGS ICS 三家 09-28 决定；DNV／ICMQ／韩国 KSA 三家 10-23 决定、11-03 公布）；与韩国 NIER 签署合作"
NAB("ESYD")["rm"] = "第三国通道；已出 EmiCert（874-9）；TÜV Austria Hellas 官宣获认可但 ESYD 名录（876-6）无 CBAM 栏目，仍列待核验"
NAB("RvA")["rm"] = "第三国通道；已出 ISSC（V118，埃及法人，2026-10-22，临时认可至 2027-11-01；RvA 采 TAB 程序，见证首次核查后转常规认可）；SoP 备注另载「与土耳其 TURKAK 的协议」"
NAB("Swedac")["rm"] = "第三国通道；SoP 11-13 版载与乌克兰 NAAU、英国 UKAS、印度 NABCB 的安排；已出 Intertek（1639）"


# ---------------------------------------------------------------------------
# 6. timeline：补记节点 + 把 11-15 置为已过
# ---------------------------------------------------------------------------
tl = d["timeline"]
def add_tl(date, title, sub, done, at=None):
    item = {"d": date, "t": title, "s": sub, "done": done}
    idx = len(tl) if at is None else at
    tl.insert(idx, item)

for t in tl:
    if t["d"] == "2026-11-15":
        t["done"] = 1

# 追加本期补记节点（放在 11-15 之后、2027 节点之前）
extra = [
    {"d": "2026-10-23", "t": "ACCREDIA 决议一次批复三家（DNV／ICMQ／韩国 KSA）",
     "s": "CSA CI 决定 2026-11-03 官网公布；三家范围与证书号见登记簿。KSA 为第 2 家欧盟境外持证法人。", "done": 1},
    {"d": "2026-11-05", "t": "BELAC 认可 SGS BELGIUM N.V.（005-VV V8/1）",
     "s": "附件有效期至 2030-10-31，逐组 I–VIII、LI、LII 共 10 组，缺 L；SGS 集团第 2 个持证法人。", "done": 1},
    {"d": "2026-11-13", "t": "欧委会 State-of-play 换版至 11-13 版",
     "s": "四列合计仍为 24 / 20 / 7 / 7，逐行统计与合计行相符；Swedac 行新增印度 NABCB 安排。", "done": 1},
    {"d": "2026-11-17", "t": "DAkkS 首项 CBAM 认可：verico SCE",
     "s": "附件 D-VS-19003-01-01，有效期至 2029-01-18；全部 11 组，LII 限与 I–V 组并用。", "done": 1},
    {"d": "2026-11-18", "t": "DAkkS 认可 TÜV SÜD Industrie Service GmbH",
     "s": "附件 D-VS-14153-01-01，有效期至 2028-12-10；全部 11 组，LII 附条件，现场核查国别为弹性范围。", "done": 1},
]
# 找到 2027-01 的位置，插在它前面
pos = next((i for i, t in enumerate(tl) if t["d"] == "2027-01"), len(tl))
for e in extra:
    tl.insert(pos, e); pos += 1


# ---------------------------------------------------------------------------
# 7. cases：新增本期案例
# ---------------------------------------------------------------------------
new_cases = [
    {
        "d": "2026-11-30", "type": "重大补录",
        "t": "三周没更新，名单从 8 家变成 13 家——漏掉的那 5 家，全都不在新闻稿里",
        "s": "本期一次性补录 2026-11-10 至 11-30 三周窗口：ACCREDIA 2026-10-23 委员会决定（11-03 官网公布）"
             "一次批复 DNV Business Assurance Italy、ICMQ、韩国标准协会 KSA 三家；德国 DAkkS 于 11-17、11-18 "
             "分别向 verico SCE、TÜV SÜD Industrie Service 签发认可。加上此前补录的 SGS Belgium，"
             "实际发证的 NAB 由 5 家增至 <b>6 家</b>。关键细节：<b>ACCREDIA 官网新闻稿至今仍写「首批三家」"
             "（页面日期 2026-10-06），ICMQ 更是连一份公开官宣都没有</b>——它们只存在于 NAB 的委员会决定与"
             "在线登记簿里。同时，BELAC 官方 005-VV 附件 V8/1 早已公开，把上期「SGS Belgium 编号／逐组附件／"
             "有效期均未载明」三项一次补齐。",
        "takeaway": "<b>新闻稿不是名录。</b>本期漏采的根因，是过去几期只复核机构 news 区与行业公众号名单，"
                    "没有逐条比对 NAB 的委员会决定、认可证书附件与在线登记簿——这正是本榜 V3 起反复强调、"
                    "技能里也写明「别只盯新闻稿」的教训，本期再次踩中并已写入勘误。对企业的直接含义："
                    "<b>不要用任何一份「已获认可机构名单」当采购依据</b>（本期各二手源给出 10／11／13 家三个不同数字），"
                    "只按发证 NAB 的决议／证书附件逐条核。另外，新进的 5 家里，ICMQ 只有 5 组、KSA 只有 5 组，"
                    "verico 与 TÜV SÜD 的 LII 都附「仅与 I–V 组并用」条件，<b>「11 组全覆盖」也不等于无条件可用</b>。",
        "tags": ["重大补录", "ACCREDIA 决议", "DAkkS", "登记簿", "不盯新闻稿"],
        "src": "ACCREDIA 2026-10-23 CSA CI 决定（11-03 公布）及登记簿；DAkkS 官网认可名录 D-VS-19003-01-01 / D-VS-14153-01-01；BELAC 005-VV V8/1 官方附件",
    },
    {
        "d": "2026-11-30", "type": "口径辨异",
        "t": "为什么各家都在说「13 家」，但名单对不上？二手源只能当线索",
        "s": "本期检索到的公开计数互不一致：cbamguide（截至 11-24）11 家、知乎（11-18）10 家、"
             "decarbonpro 与普森哲均称 13 家、本榜补录后 13 家。差别主要来自三处："
             "①<b>是否计入只有官宣、NAB 名录无 CBAM 条目的 TÜV AUSTRIA HELLAS</b>（本榜计入但标 27.5 待核验，"
             "decarbonpro 不计入）；②<b>是否计入单一二手源、ESYD 名录未定位到的 TUV HELLAS (TÜV NORD)／证书 884-6</b>"
             "（decarbonpro 计入，本榜按纪律挂待核验、不建卡）；③ACCREDIA 10-23 决议三家与 DAkkS 两家的收录时点不同。"
             "本榜复核 ESYD 官网 17029 名录可见 25 家在册，TÜV AUSTRIA HELLAS 证书 876-6 在列但 scope 无 CBAM 栏目，"
             "未见 884-6 或「TUV HELLAS (TÜV NORD)」主体。",
        "takeaway": "<b>机构数从来不是结论。</b>本榜衡量的是「在 NAB 官方公示渠道能验到什么程度」，"
                    "所以宁可把只有官宣的机构收进来标低分、把查不到一手文件的线索挂待核验，也不替读者下结论。"
                    "企业读到任何「已有 N 家」的说法，正确动作只有一个：<b>向候选机构索取认可证书附件原件，"
                    "对照 (EU) 2025/2551 附件 I 的 11 个活动组逐组核</b>；拿不出原件的，先按未获认可处理。"
                    "两家「TÜV … HELLAS」名称相近，签约时以证书上的<b>法人全称与证书编号</b>区分。",
        "tags": ["二手源", "口径差异", "待核验项", "ESYD", "TÜV"],
        "src": "cbamguide.com 核查机构追踪页（11-24）；decarbonpro《At least thirteen CBAM verifiers…》（11-24）；ESYD 官网 17029 名录（2026-11-30 复核）",
    },
]
for c in new_cases:
    d["cases"].insert(0, c)


# ---------------------------------------------------------------------------
# 8. 写回 + 自检
# ---------------------------------------------------------------------------
json.dump(d, open(JSONF, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# 自检
v = d["verifiers"]
dims = {x["k"]: x["w"] for x in d["dims"]}
print("机构数:", len(v))
print("打分维度:", dims, "合计", sum(dims.values()))
for x in v:
    s = sum(dims[k] * x["d"].get(k, 0) for k in dims)
    print(f"  {s:>5.1f}  {len(x['scopeGroups']):>2}组  {x['nameEn'][:52]:<52} nab={x['d']['nab']} cert={x['d']['cert']} scope={x['d']['scope']}")
print("changelog 前两条:", [(c["d"], "errata" if c.get("errata") else "main") for c in d["meta"]["changelog"][:2]])
print("cases:", len(d["cases"]), "timeline:", len(d["timeline"]))
print("dataAsOf:", d["meta"]["dataAsOf"], "sopDate:", d["meta"]["sopDate"], "officialListCount:", d["meta"]["officialListCount"])

"""Worked specimen: one reference-density plate built in both themes.

usage: python -I specimen.py <out_dir>
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plate_kit import T1, T2, T3, T4, T5, T6, Plate, to_pdf  # noqa: E402


def build(theme):
    p = Plate(6150, 6250, theme)
    W = p.w

    # ---- header
    p.lockup(150, 135, "ACME.RESEARCH")
    p.run(150, 271, [("THE ORDER-TO-CASH SYSTEM ", "ink1"), ("VISUALIZED", "ink2")], T1, track=-4)
    p.text(150, 441, "A COMPLETE OVERVIEW OF ACTORS, DOCUMENTS AND FLOWS, CIRCA. 2026", 23, "sub",
           weight="normal", track=11)
    p.path([(171, 555), (W - 150, 555)], color="faint")
    p.para(W - 800, 428, ["CONSULT THE CHART LEGEND AT THE BOTTOM", "FOR AN EXPLANATION OF COMPLEX TERMS"],
           T4, 40, color="note")
    p.out.append('<circle cx="%d" cy="452" r="46" fill="%s"/>' % (W - 185, p.c("badge")))
    p.text(W - 185, 428, "i", 48, "bg", "middle")

    # ---- column headers (four equal columns)
    cols = [(150, 1562), (1562, 2975), (2975, 4387), (4387, 6000)]
    heads = [("ORDER CAPTURE", ["WHERE DEMAND ENTERS THE SYSTEM"]), ("FULFILMENT", ["PICK, PACK AND SHIP"]),
             ("INVOICING", ["BILLING AND CREDIT CONTROL"]), ("SETTLEMENT", ["HOW CASH REACHES", "THE BANK"])]
    for (x0, x1), (title, caption) in zip(cols, heads):
        p.colhead((x0 + x1) / 2, 654, title, caption, x0, x1, 708)
    cx1, cx2, cx3 = 856, 2268, 3681

    # ---- column 4: start here, paragraph, note, settlement bank
    lx, rx, cy = p.start(5593, 870)
    p.path([(rx, cy), (6000, cy)], role="entry", tcap="end")
    p.path([(lx, cy), (5100, cy), (5100, 1000)], role="entry", arrow="end")
    p.para(5270, 1040, ["EVERY ORDER PASSES THROUGH", "FOUR SYSTEMS BEFORE CASH", "REACHES THE BANK"],
           T4, 40, weight="normal", color="body")
    p.info(5730, 1150, 270, ["THREE-WAY MATCH", "MEANS ORDER,", "RECEIPT AND", "INVOICE AGREE"])
    p.path([(5270, 1170), (5270, 1250)], color="head", style="dotted", arrow="end")
    p.node(4700, 1300, 1300, 560, stroke="box")
    p.node(4735, 1335, 1230, 490, stroke="inner", dash="5 5")
    p.display(5350, 1400, "BANK", "(SETTLEMENT AGENT)", "LOCKBOX AND ACCOUNTS RECEIVABLE")
    p.label(4900, 1600, 450, 90, "PAYMENT FILE", "official")
    p.label(5500, 1600, 420, 90, "REMITTANCE", "aux")
    p.path([(4700, 1645), (4530, 1645), (4530, 1120), (4387, 1120)], role="primary", style="dotted", arrow="end")
    p.step(4615, 1180, ["CASH IN", "T+1"], "primary")

    # ---- column 3: ERP container with nested boxes, steps, note, tag row
    p.node(3060, 880, 1240, 1010, stroke="box")
    p.text(cx3, 918, "ERP CORE", T3, "infra", "middle")
    p.fnote(cx3 + p.tw("ERP CORE", T3) / 2 + 22, 922, 1, "infra")
    p.text(cx3, 958, "BILLING MODULE", T6, "dfn", "middle", weight="normal")
    p.node(3095, 1000, 1170, 850, stroke="inner", dash="5 5")
    p.label(3140, 1060, 540, 90, "INVOICE", "primary")
    p.label(3700, 1060, 520, 90, "CREDIT NOTE", "caution")
    p.step(cx3, 1230, ["ISSUE", "DAY 0"], "infra")
    p.step(cx3, 1320, ["DELIVER", "DAY 1"], "infra")
    p.step(cx3, 1410, ["RECONCILE", "DAY 2-30"], "infra")
    p.info(3140, 1540, 1080, [[("AN ", "infra"), ("INVOICE", "primary"), (" IS BILLED BY THE", "infra")],
                              [("ERP CORE. UNPAID ITEMS ARE SOLD TO THE", "infra")],
                              [("FACTORING VEHICLE", "mech"), (" AT A DISCOUNT.", "infra")]], "infra")
    p.path([(cx3, 1890), (cx3, 1950)], color="head", style="dotted")
    p.bracket(cx3 - 60, 1950, "primary", 120, 40)
    w = p.tw("[ B2B ] [ CREDIT ] STANDARD", 20)
    p.tagrow(cx3 - w / 2, 2010, [["B2B"], ["CREDIT"], "STANDARD"], "primary", 20)

    # ---- column 2: warehouse, step chain, factoring vehicle
    p.display(cx2, 890, "WMS", "(WAREHOUSE)", "PICK, PACK AND SHIP")
    p.path([(1760, 1050), (2780, 1050)], role="primary", tcap="start", arrow="end")
    p.step(1900, 1090, ["PICK", "LINE 1"], "primary")
    p.step(cx2, 1090, ["PACK", "LINE 2"], "primary")
    p.step(2636, 1090, ["SHIP", "LINE 3"], "official")
    p.node(1700, 1300, 1136, 430, role="mech")
    p.text(cx2, 1350, "FACTOR", T3, "mech", "middle")
    p.fnote(cx2 + p.tw("FACTOR", T3) / 2 + 22, 1354, 2, "mech")
    p.text(cx2, 1392, "(FACTORING VEHICLE)", T5, "body", "middle")
    p.label(1830, 1480, 876, 90, "DISCOUNTED RECEIVABLES", "mech")
    p.path([(2836, 1515), (3060, 1515)], role="mech", style="dotted", tcap="end")
    p.path([(1700, 1515), (1562, 1515)], role="mech", style="dotted", tcap="start")

    # ---- column 1: sales desk, CRM, quote and order
    p.run(cx1 - p.tw("SALES DESK", T3) / 2, 890, [("SALES", "ink1"), (" DESK", "primary")], T3)
    p.fnote(cx1 + p.tw("SALES DESK", T3) / 2 + 22, 894, 1, "primary")
    p.para(cx1, 932, ["QUOTES AND", "CONTRACTS"], T5, 26, color="body")
    p.display(cx1, 1100, "CRM", "(CUSTOMER RECORDS)")
    p.label(300, 1300, 440, 90, "QUOTE", "primary")
    p.label(820, 1300, 560, 90, "SALES ORDER", "primary")
    p.path([(540, 1345), (820, 1345)], role="primary", arrow="end")
    p.path([(1380, 1345), (1562, 1345)], role="primary", tcap="start", arrow="end")

    # ---- row 2: exceptions, time rail with numbered bands, table and bars, balance sheet
    p.band(cx1, 2200, "EXCEPTIONS", 150, 1562, "caution")
    p.strike(260, 2290, "BACKORDER")
    p.strike(260, 2380, "PRICING ERROR")
    p.strike(260, 2470, "DUPLICATE ORDER")
    p.text(cx1, 2560, "MAX CREDIT EXPOSURE", T4, "caution", "middle")
    p.path([(200, 2620), (1500, 2620)], role="caution", style="dashed", tcap="both", bright=True)
    p.path([(520, 2940), (520, 2650)], role="caution", style="dotted", arrow="end")
    p.path([(1180, 2940), (1180, 2650)], role="official", style="dotted", arrow="end")
    p.step(520, 2970, ["ORDER HELD", "MANUAL REVIEW"], "caution")
    p.step(1180, 2970, ["ORDER PASSED", "AUTO-RELEASED"], "official")
    p.para(cx1, 3230, [[("ORDERS THAT ", "body"), ("DON'T", "caution"), (" PASS CHECKS", "body")],
                       "ARE HELD FOR MANUAL REVIEW"], T5, 30, weight="normal", color="body")

    bands = [("[1] CAPTURE", "SALES ORDER ENTERED IN CRM"), ("[2] FULFIL", "WAREHOUSE PICKS AND PACKS"),
             ("[3] SHIP", "CARRIER COLLECTS THE GOODS"), ("[4] BILL", "ERP ISSUES THE INVOICE"),
             ("[5] COLLECT", "BANK APPLIES CASH TO THE ORDER")]
    p.rail(1700, 2147, 3340, ["T+0", "T+1", "T+2", "T+5", "T+35"], "primary", step=225, align=2260)
    for i, (title, caption) in enumerate(bands):
        p.band(2400, 2250 + i * 225, title, 1900, 2900)
        p.text(2400, 2290 + i * 225, caption, T6, "dfn", "middle", weight="normal")

    p.band(cx3, 2200, "REFERENCE TABLE", 3060, 4300)
    p.table(3100, 2260, [500, 620, 100], ["TERM", "ALSO KNOWN AS", "DAYS"],
            [(["NET-30", "STANDARD INVOICE", "30"], "primary"), (["NET-60", "EXTENDED TERMS", "60"], "mech"),
             (["DUE ON RECEIPT", "COD", "0"], "official"), (["PREPAYMENT", "ADVANCE", "-7"], "caution")])
    p.text(3100, 2570, "FORMULA", T6, "dfn", weight="normal")
    p.label(3100, 2600, 1220, 100,
            [("DSO = (", "ink1"), ("RECEIVABLES", "primary"), (" / ", "ink1"), ("SALES", "infra"),
             (") X ", "ink1"), ("365", "caution")], cap=T3)
    p.text(cx3, 2760, "NET CHANGE", T6, "dfn", "middle", weight="normal")
    p.label(3100, 2790, 580, 90, "RECEIVABLES -$1.2M", "caution")
    p.path([(3680, 2835), (3740, 2835)], role="official", arrow="end")
    p.label(3740, 2790, 580, 90, "CASH +$1.2M", "official")
    p.text(3100, 2960, "REVENUE MIX BY SEGMENT (%)", T6, "dfn", weight="normal")
    xx = 3100
    for text, width, role in (("B2B 50%", 610, "primary"), ("MARKETPLACE 30%", 366, "infra"), ("RETAIL 20%", 244, "mech")):
        p.rect(xx, 2990, width, 76, "t_" + role, 0, fill="t_" + role)
        p.text(xx + width / 2, 3017, text, T5, role, "middle")
        xx += width

    p.band(5350, 2200, "BALANCE SHEET", 4700, 6000)
    p.taccount(4700, 2260, 1300, 520, "ASSETS", "LIABILITIES",
               [(("RESERVES +$1.2M", "official"), ("DEPOSITS +$1.2M", "official")),
                (("LOANS -$0.4M", "caution"), ("PAYABLES -$0.3M", "caution")),
                (("SECURITIES +$0.2M", "infra"), None)])
    p.text(5350, 2830, "CHECKS BEFORE RELEASE", T6, "dfn", "middle", weight="normal")
    p.checklist(4880, 2870, ["THREE-WAY MATCH PASSED", "CREDIT LIMIT CONFIRMED", "TERMS CONFIRMED BY BUYER"])
    p.node(4700, 3090, 1300, 220, None, 4, stroke="t_caution", dash="24 14")
    p.text(5350, 3120, "OUTCOME", T4, "caution", "middle")
    p.para(5350, 3165, [[("CASH APPLIED ", "body"), ("ON TIME", "official")],
                        [("DSO ", "body"), ("UNCHANGED AT 38 DAYS", "caution")]], T5, 32, weight="normal", color="body")

    # ---- legend band
    p.out.append('<circle cx="1965" cy="3532" r="10" fill="none" stroke="%s" stroke-width="4"/>' % p.c("head"))
    p.text(1995, 3522, "CHART LEGEND", T4, "head")

    def blockhead(cx, y, label):
        p.out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="none" stroke="%s" stroke-width="3"/>'
                     % (cx - p.tw(label, T5) / 2 - 22, y + 8, p.c("dfn")))
        p.text(cx - p.tw(label, T5) / 2, y, label, T5, "dfn", weight="normal")

    blockhead(620, 3590, "SYSTEM TERMINOLOGY")
    y = p.legend_term(150, 3650, [("THREE-WAY MATCH", "ink1")],
                      ["INVOICE, RECEIPT AND ORDER MUST AGREE", "BEFORE ANY PAYMENT IS RELEASED"])
    y = p.legend_term(150, y, [("FACTORING (A.K.A. ", "ink1"), ("DISCOUNTING", "mech"), (")", "ink1")],
                      ["SELLING UNPAID INVOICES TO A VEHICLE", "AT A DISCOUNT TO GET CASH SOONER"])
    y = p.legend_term(150, y, [("DAYS SALES OUTSTANDING (", "ink1"), ("DSO", "caution"), (")", "ink1")],
                      ["THE AVERAGE NUMBER OF DAYS BETWEEN", "INVOICING AND COLLECTING CASH"])
    y = p.legend_term(150, y, [("CREDIT REVIEW", "ink1")],
                      ["MANUAL CHECK OF AN ORDER THAT BREACHES", "THE MAXIMUM CREDIT EXPOSURE"])

    blockhead(2950, 3590, "MAP FLOW")
    p.path([(2250, 3662), (2600, 3662)], color="head", style="dotted", arrow="end")
    p.text(2640, 3655, "INFORMATION OR STATUS FLOW", T6, "dfn", weight="normal")
    p.path([(2250, 3712), (2600, 3712)], role="primary", tcap="both")
    p.text(2640, 3705, "DOCUMENT OR CASH FLOW, IN ITS ROLE HUE", T6, "dfn", weight="normal")
    p.out.append('<path d="M 2280 3742 L 2250 3762 L 2280 3782" fill="none" stroke="%s" stroke-width="3"/>' % p.c("cap"))
    p.text(2320, 3755, "READING DIRECTION, RIGHT TO LEFT", T6, "dfn", weight="normal")

    blockhead(2950, 3830, "DOCUMENTS")
    p.text(3700, 3885, "INVOICE", T3, "primary", "end")
    p.bracket(3580, 3919, "primary", 120, 40)
    w = p.tw("[ B2B ] [ CREDIT ] STANDARD", 20)
    p.tagrow(2950 - w / 2, 3985, [["B2B"], ["CREDIT"], "STANDARD"], "primary", 20)
    p.para(2950, 4023, ["BILLED BY THE ERP CORE", "PAID ON NET-30 TERMS"], T6, 25, weight="normal", color="dfn")
    p.text(3700, 4115, "FACTORING NOTICE", T3, "mech", "end")
    p.bracket(3580, 4149, "mech", 120, 40)
    w = p.tw("[ DISCOUNTED ] NON-RECOURSE", 20)
    p.tagrow(2950 - w / 2, 4215, [["DISCOUNTED"], "NON-RECOURSE"], "mech", 20)
    p.para(2950, 4253, ["ISSUED WHEN RECEIVABLES ARE SOLD", "TO THE FACTORING VEHICLE"], T6, 25, weight="normal", color="dfn")

    blockhead(890, 4380, "COLOUR KEY")
    key = (("official", "OFFICIAL OR SETTLED"), ("infra", "SYSTEM OR PLATFORM"), ("primary", "PRIMARY DOCUMENT"),
           ("aux", "AUXILIARY PARTY"), ("mech", "SPECIAL MECHANISM"), ("caution", "EXCEPTION OR LOSS"),
           ("entry", "START OR ENTRY"))
    for i, (role, text) in enumerate(key):
        p.label(150 + (i % 4) * 380, 4440 + (i // 4) * 90, 340, 66, text, role, cap=T6)
    blockhead(2950, 4380, "FOOTNOTES")
    for i, line in enumerate(["1) ERP = ENTERPRISE RESOURCE PLANNING, THE SYSTEM OF RECORD.",
                              "2) FACTORING = SELLING UNPAID INVOICES AT A DISCOUNT.",
                              "3) DSO IS MEASURED FROM INVOICE DATE TO CASH DATE."]):
        p.text(2250, 4445 + i * 30, line, T6, "dfn", weight="normal")

    p.node(150, 4640, 3550, 580, stroke="box")
    p.text(280, 4680, '"DSO, WORKED"', T4, "ink1")
    p.text(300, 4770, "DSO =", T2, "ink1")
    fx = 300 + p.tw("DSO =", T2) + 40
    p.text(fx + 330, 4760, "RECEIVABLES", T4, "primary", "middle")
    p.path([(fx, 4800), (fx + 660, 4800)], color="ink1")
    p.text(fx + 330, 4822, "REVENUE", T4, "infra", "middle")
    p.text(fx + 700, 4770, "X 365 =", T2, "ink1")
    p.text(fx + 720 + p.tw("X 365 =", T2), 4770, "38 DAYS", T2, "caution")
    p.rect(2250, 4680, 680, 500, "caution", 4, dash="24 14")
    p.text(2590, 4715, "WITHOUT FACTORING", T4, "caution", "middle")
    p.text(2590, 4770, "45", 90, "caution", "middle")
    p.para(2590, 4880, ["DAYS SALES OUTSTANDING", "CASH TIED UP IN RECEIVABLES"], T6, 25, weight="normal", color="dfn")
    p.rect(2970, 4680, 680, 500, "official", 4)
    p.text(3310, 4715, "WITH FACTORING", T4, "official", "middle")
    p.text(3310, 4770, "12", 90, "official", "middle")
    p.para(3310, 4880, ["DAYS SALES OUTSTANDING", "CASH RAISED AT A DISCOUNT"], T6, 25, weight="normal", color="dfn")

    p.text(4975, 3520, "TRADE LOGISTICS", T3, "ink1", "middle")
    p.text(4975, 3557, "I.E. HOW A PAYMENT IS EXECUTED IN THIS SYSTEM", T6, "dfn", "middle", weight="normal")
    p.node(3950, 3610, 2050, 800, stroke="box")
    p.text(4975, 3645, '"THREE-WAY MATCH"', T4, "ink1", "middle")
    p.text(4400, 3682, "SOURCE DOCUMENTS", T6, "dfn", "middle", weight="normal")
    for yy, text, role in ((3720, "PURCHASE ORDER", None), (3840, "GOODS RECEIPT", None), (3960, "INVOICE", "primary")):
        p.label(4150, yy, 500, 90, text, role)
        p.path([(4650, yy + 45), (4760, yy + 45)], role="primary")
    p.path([(4760, 3765), (4760, 4005)], role="primary", tcap="both")
    p.path([(4760, 4005), (4880, 4005)], role="official", arrow="end")
    p.label(4880, 3960, 400, 90, "PAYMENT", "official")
    p.path([(5080, 4050), (5080, 4130)], role="official", style="dotted", arrow="end")
    p.step(5080, 4160, ["CASH APPLIED", "T+35"], "official")
    p.checklist(4880, 4240, ["MATCH PASSED", "LIMIT CONFIRMED", "TERMS CONFIRMED"])
    p.node(3950, 4470, 2050, 750, stroke="box")
    p.text(4975, 4505, '"CASH APPLICATION"', T4, "ink1", "middle")
    p.label(4110, 4580, 500, 90, "BANK FILE", "official")
    p.label(4725, 4580, 500, 90, "ERP CORE", "infra")
    p.label(5340, 4580, 500, 90, "CRM", "primary")
    p.path([(4610, 4625), (4725, 4625)], role="official", arrow="end")
    p.path([(5225, 4625), (5340, 4625)], role="infra", arrow="end")
    p.step(4360, 4700, ["REMITTANCE", "PARSED"], "official")
    p.step(4975, 4700, ["INVOICE", "MARKED PAID"], "infra")
    p.step(5590, 4700, ["ORDER", "CLOSED"], "primary")
    p.path([(5590, 4790), (5590, 4880), (4360, 4880), (4360, 4790)], role="primary", style="dotted", arrow="end")
    p.text(4975, 4920, "STATUS FLOWS BACK AND CLOSES THE ORDER", T6, "dfn", "middle", weight="normal")

    p.footer("DISCLAIMER: THE NAMES AND FIGURES ON THIS PLATE ARE ILLUSTRATIVE ONLY.",
             "(C) 2026 ACME RESEARCH. ALL RIGHTS RESERVED.")
    return p


out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for theme in ("dark", "light"):
    stem = os.path.join(out, "specimen-" + theme)
    page = build(theme).write(stem, "Order-to-cash specimen")
    print(theme, "font:", build(theme).font, "->", to_pdf(page, stem + ".pdf"))

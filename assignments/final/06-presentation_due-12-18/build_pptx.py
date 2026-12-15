"""Build the SummerNest final presentation (10 slides, native editable text, speaker notes).
Run with a Python that has python-pptx:  <venv>/bin/python build_pptx.py
Output: SummerNest-final-presentation.pptx in this folder."""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt
from lxml import etree

HERE = Path(__file__).parent
OUT = HERE / "SummerNest-final-presentation.pptx"

FONT = "Calibri"
INK = RGBColor(0x16, 0x18, 0x17)
SOFT = RGBColor(0x6F, 0x75, 0x71)
RULE = RGBColor(0xD3, 0xD6, 0xD2)
ACCENT = RGBColor(0x2D, 0x6E, 0x9E)
TINT = RGBColor(0xE8, 0xF0, 0xF6)
BG = RGBColor(0xFA, 0xFA, 0xF8)

W, H = 13.333, 7.5
L, R = 0.75, 0.75
CW = W - L - R

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
BLANK = prs.slide_layouts[6]


# ---------- helpers ----------
def run(p, text, size=16, bold=False, color=INK, italic=False):
    r = p.add_run()
    r.text = text
    f = r.font
    f.name, f.size, f.bold, f.italic = FONT, Pt(size), bold, italic
    f.color.rgb = color
    return r


def box(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, fill=None, pad=0.0):
    """paras: list of (runs, opts). runs: list of (text, size, bold, color)."""
    shp = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(pad))
    first = True
    for runs, opts in paras:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = opts.get("align", PP_ALIGN.LEFT)
        p.space_before = Pt(opts.get("before", 0))
        p.space_after = Pt(opts.get("after", 0))
        p.line_spacing = opts.get("ls", 1.05)
        for rr in runs:
            run(p, *rr)
    return shp


def rect(slide, x, y, w, h, color):
    s = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = color
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def line(slide, x, y, w, color=INK, weight=1.0):
    c = slide.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w), Inches(y))
    c.line.color.rgb = color
    c.line.width = Pt(weight)
    return c


def _border(cell, edge, color, width_pt):
    tcPr = cell._tc.get_or_add_tcPr()
    tag = {"B": "a:lnB", "T": "a:lnT", "L": "a:lnL", "R": "a:lnR"}[edge]
    for old in tcPr.findall(qn(tag)):
        tcPr.remove(old)
    ln = etree.SubElement(tcPr, qn(tag), w=str(int(width_pt * 12700)), cap="flat", cmpd="sng", algn="ctr")
    if color is None:
        etree.SubElement(ln, qn("a:noFill"))
    else:
        sf = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(sf, qn("a:srgbClr"), val=str(color))


def table(slide, x, y, widths, rows, size=14, head_size=11, row_h=0.42, bold_first=True,
          highlight_rows=(), head=True):
    """rows[0] is the header if head=True. Cell = str or list of (text,size,bold,color) runs."""
    nrows, ncols = len(rows), len(widths)
    gt = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(sum(widths)), Inches(row_h * nrows))
    tbl = gt.table
    tblPr = tbl._tbl.tblPr
    for attr in ("firstRow", "bandRow"):
        tblPr.set(attr, "0")
    style = tblPr.find(qn("a:tableStyleId"))
    if style is not None:
        style.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # "No Style, No Grid"
    for j, wd in enumerate(widths):
        tbl.columns[j].width = Inches(wd)
    for i, row in enumerate(rows):
        tbl.rows[i].height = Inches(row_h)
        is_head = head and i == 0
        for j in range(ncols):
            cell = tbl.cell(i, j)
            val = row[j] if j < len(row) else ""
            cell.fill.solid()
            cell.fill.fore_color.rgb = TINT if i in highlight_rows else BG
            cell.margin_left = Inches(0.08 if j == 0 else 0.06)
            cell.margin_right = Inches(0.12)
            cell.margin_top = Inches(0.06)
            cell.margin_bottom = Inches(0.06)
            cell.vertical_anchor = MSO_ANCHOR.BOTTOM if is_head else MSO_ANCHOR.TOP
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.line_spacing = 1.0
            if isinstance(val, str):
                if is_head:
                    run(p, val.upper(), head_size, True, SOFT)
                else:
                    run(p, val, size, bold_first and j == 0, INK)
            else:
                for k, rr in enumerate(val):
                    if rr == "\n":
                        p = tf.add_paragraph()
                        p.line_spacing = 1.0
                        continue
                    run(p, *rr)
            for e in ("L", "R", "T"):
                _border(cell, e, None, 0)
            _border(cell, "B", "161817" if is_head else "D3D6D2", 1.0 if is_head else 0.75)
    return gt


def header(slide, section, title):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = BG
    box(slide, L, 0.42, 7, 0.4, [([("SummerNest", 20, True, ACCENT), ("    " + section.upper(), 11, False, SOFT)], {})])
    box(slide, W - R - 5, 0.48, 5, 0.3, [([("XIAOYU WANG & AURORA OUYANG", 11, False, SOFT)], {"align": PP_ALIGN.RIGHT})])
    box(slide, L, 0.82, CW, 0.7, [([(title, 32, True, INK)], {})])


def footer(slide, text, ai=False):
    paras = [([(text, 9, False, SOFT)], {"align": PP_ALIGN.CENTER})]
    if ai:
        paras.append(([("“Help plan and draft the final presentation for SummerNest, a verified sublet marketplace for interns” prompt. ", 9, False, SOFT),
                       ("Claude", 9, False, SOFT, True),
                       (", Opus 5.5 version, Anthropic, 15 Dec. 2026, claude.ai.", 9, False, SOFT)], {"align": PP_ALIGN.CENTER}))
    box(slide, L, H - 0.62 if ai else H - 0.45, CW, 0.5, paras)


def label(slide, x, y, w, text):
    box(slide, x, y, w, 0.3, [([(text.upper(), 11, True, ACCENT)], {})])


def band(slide, x, y, w, h, lab, text, size=20):
    rect(slide, x, y, w, h, TINT)
    rect(slide, x, y, 0.07, h, ACCENT)
    paras = [([(lab.upper(), 11, True, ACCENT)], {"after": 4})] if lab else []
    paras.append(([(text, size, True, INK)] if isinstance(text, str) else text, {}))
    box(slide, x + 0.3, y, w - 0.45, h, paras, anchor=MSO_ANCHOR.MIDDLE)


def steps(slide, x, y, w, items, gap=0.45, size=15):
    n = len(items)
    sw = (w - gap * (n - 1)) / n
    for k, (num, t, d) in enumerate(items):
        sx = x + k * (sw + gap)
        rect(slide, sx, y, sw, 0.05, ACCENT)
        paras = [([(f"{num}  ", size, True, ACCENT), (t, size, True, INK)], {"after": 3})]
        if d:
            paras.append(([(d, size - 2, False, INK)], {}))
        box(slide, sx, y + 0.12, sw, 0.9, paras)
        if k < n - 1:
            box(slide, sx + sw + 0.05, y + 0.08, gap - 0.1, 0.4, [([("→", 18, False, ACCENT)], {"align": PP_ALIGN.CENTER})])


def notes(slide, speaker, text):
    tf = slide.notes_slide.notes_text_frame
    tf.text = f"[{speaker}]\n\n" + text.strip()


def new(section, title):
    s = prs.slides.add_slide(BLANK)
    header(s, section, title)
    return s


A = ACCENT
B = "•  "  # bullet


def bullets(slide, x, y, w, h, items, size=16, gap=6):
    """items: list of run-lists (or plain strings). Each becomes one bullet line."""
    paras = []
    for it in items:
        runs = [(it, size, False, INK)] if isinstance(it, str) else it
        paras.append(([(B, size, True, A)] + runs, {"after": gap}))
    return box(slide, x, y, w, h, paras)


# ---------- 1. Product summary ----------
s = new("Product Summary", "Verified Summer Sublets for Interns")
band(s, L, 1.75, CW, 0.95, "What SummerNest is",
     [("Verified summer sublets for interns  ·  ", 21, True, INK), ("Seattle", 21, True, A), (" ↔ ", 21, True, INK),
      ("SF Bay Area", 21, True, A), ("  ·  6 schools", 21, True, INK)])
table(s, L, 3.0, [2.2, 4.6, 5.03], [
    ["Segment", "Need", "We offer"],
    ["Renters", "A safe room for my internship dates", "Verified rooms matched to your dates"],
    ["Hosts", "Fill my room while I'm away", "A verified student whose dates match"],
], size=18, row_h=0.6)
bullets(s, L, 5.0, CW, 1.5, [
    [("Free", 18, True, INK), (" to list and verify a room", 18, False, INK)],
    [("$29 a year", 18, True, A), (" unlocks full details and chat", 18, False, INK)],
    [("One membership", 18, True, INK), (" covers both roles: many students host and rent", 18, False, INK)],
], gap=8)
footer(s, "Sources: SummerNest Midterm Report, Oct. 2026 (customer research, survey of 30 students).")
notes(s, "Xiaoyu", "See speaker-notes.md")

# ---------- 2. Channels: USP + distribution ----------
s = new("Channels", "How Students Get SummerNest")
band(s, L, 1.75, CW, 1.0, "Unique selling proposition", "Every room verified in person, matched to your internship dates, for $29 a year.", 21)
label(s, L, 3.05, 6.0, "Distribution")
table(s, L, 3.35, [2.7, 3.3], [
    ["Channel", "Why"],
    [[("Web app", 16, True, INK), "\n", ("no download", 12, False, SOFT)], "Used once or twice in college"],
    [[("School offices", 16, True, INK), "\n", ("career, international, housing", 12, False, SOFT)], "Students with offers already go there"],
], size=16, row_h=0.62)
label(s, 7.35, 3.05, 5.23, "How we win school offices")
bullets(s, 7.35, 3.45, 5.23, 2.6, [
    [("We give: ", 16, True, A), ("a free, verified housing resource", 16, False, INK)],
    [("No ads, no fees", 16, False, INK)],
    [("Trust: ", 16, True, A), ("rooms checked by a person, no commission, school email only", 16, False, INK)],
    [("Start: ", 16, True, A), ("UW Career & Internship Center, international student offices", 16, False, INK)],
], gap=8)
footer(s, "Sources: SummerNest Midterm Report, Oct. 2026; careers.uw.edu.")
notes(s, "Xiaoyu", "See speaker-notes.md")

# ---------- 3. Promotion + budget ----------
s = new("Channels", "How We Promote It")
label(s, L, 1.75, 6.2, "Priorities (class data)")
table(s, L, 2.05, [0.45, 2.75, 3.0], [
    ["#", "Channel", "Why"],
    ["1", "Ambassadors, 2 per school", "39% dislike website ads"],
    ["2", "Instagram", "71% use it, photo-first"],
    ["3", "Facebook housing groups", "70% use it, sublets live there"],
    ["", [("Skip: TV, radio, print", 15, True, SOFT)], "Lowest use at our age"],
], size=15, row_h=0.55, bold_first=False)
label(s, 7.4, 1.75, 5.18, "Budget → results (estimate)")
table(s, 7.4, 2.05, [2.0, 1.1, 2.08], [
    ["Channel", "Cost", "Sign-ups"],
    [[("Ambassadors", 15, True, INK), "\n", ("12 × $100", 12, False, SOFT)], "$1,200", [("1,200", 15, True, INK), "\n", ("+ 120 rooms", 12, False, SOFT)]],
    [[("Social ads", 15, True, INK)], "$3,000", [("1,466", 15, True, INK)]],
    [[("Total", 15, True, A)], [("$4,200", 15, True, A)], [("2,666", 15, True, A), "\n", ("$1.58 each (target ≤ $2.25)", 12, False, SOFT)]],
], size=15, row_h=0.6, highlight_rows=(3,))
band(s, L, 5.5, CW, 0.8, "Timing",
     [("Hosts first: Jan to Feb   →   Renters: Feb to May", 18, True, INK)])
footer(s, "Sources: “Media and Marketing Statistics by Age,” INFO 6215 class deck (Pew 2021, Nielsen 2020, AudienceProject 2018 to 2020), p. 18, 20, 21; SummerNest Midterm Report.")
notes(s, "Xiaoyu", "See speaker-notes.md")

# ---------- 4. Growth engine ----------
s = new("Growth & Commercialization", "How SummerNest Grows")
band(s, L, 1.75, CW, 0.95, "Engine of growth: viral",
     [("Hosts and renters are the same students. Every member can share.", 20, True, INK)])
box(s, L, 2.82, CW, 0.4, [([("Not paid: ", 14, True, INK), ("$29 is too small to fund ads     ", 14, False, SOFT),
                            ("Not sticky: ", 14, True, INK), ("used once or twice in college", 14, False, SOFT)], {})])
steps(s, L, 3.4, CW, [
    ("1", "Seed", "Schools + ambassadors, every season"),
    ("2", "Share", "Listings to classmates"),
    ("3", "Sign up", "School email link"),
    ("4", "Pay", "$29 to chat  ↻ 2"),
], size=16)
table(s, L, 4.6, [3.4, 4.6, 3.83], [
    ["Metric", "Measured by", "Target"],
    ["Viral coefficient", "Share-link sign-ups ÷ members", [("≥ 0.3", 16, True, A), ("  < 1, so seeding is a must", 12, False, SOFT)]],
    ["Sign-up to paid", "Sign-ups who buy $29", [("30%", 16, True, A), ("  break-even 309 members", 12, False, SOFT)]],
    ["Host join-to-reply", "Hosts who pay to reply", [("≥ 10%", 16, True, A), ("  else replies go free", 12, False, SOFT)]],
], size=15, row_h=0.46)
footer(s, "Sources: Ries, The Lean Startup, Ch. 10 (engines of growth); INFO 6215 Lecture 9, “Growth & Monetization.”")
notes(s, "Xiaoyu", "See speaker-notes.md")

# ---------- 5. Money ----------
s = new("Growth & Commercialization", "How SummerNest Makes Money")
label(s, L, 1.75, 5.8, "Pricing")
box(s, L, 2.05, 5.8, 0.55, [([("$29 a year, one price", 28, True, INK)], {})])
bullets(s, L, 2.75, 5.8, 1.2, [
    "Airbnb fees ≈ $700 a summer",
    "Free to list and verify. No commission",
], size=16)
label(s, L, 4.05, 5.8, "Why 30% pay")
bullets(s, L, 4.4, 5.8, 1.8, [
    [("Must pay to chat", 16, True, INK)],
    [("Real need: ", 16, True, INK), ("offer + move-in date", 16, False, INK)],
    [("Survey: ", 16, True, INK), ("37% said they'd pay", 16, False, INK)],
], size=16)
label(s, 7.3, 1.75, 5.3, "Year 1")
table(s, 7.3, 2.05, [3.3, 1.98], [
    ["Step", "Number"],
    ["Sign-ups (channels)", "2,666"],
    [[("+ viral × 1.3", 15, True, INK), ("  estimate", 12, False, SOFT)], "3,466"],
    [[("30% pay $29", 15, True, INK)], "1,040"],
    [[("Revenue", 16, True, A)], [("$30,160", 20, True, A)]],
    [[("Operating profit", 15, True, INK)], [("$19,634", 16, True, INK)]],
], size=15, row_h=0.5, highlight_rows=(4,))
band(s, 7.3, 5.35, 5.28, 0.9, "Break-even",
     [("309 members (8.9% of sign-ups)", 18, True, INK)])
footer(s, "Sources: SummerNest Midterm Report, Oct. 2026 (funnel, survey, benchmarks); INFO 6215 Lecture 9 (value-based pricing).")
notes(s, "Xiaoyu", "See speaker-notes.md")

# ---------- 6. MSP: three sides ----------
s = new("Multi-sided Platform", "Three Sides, One Platform")
band(s, L, 1.75, CW, 0.9, "New third side: employers",
     [("Companies hiring summer interns in ", 20, True, INK), ("Seattle", 20, True, A), (" and the ", 20, True, INK), ("Bay Area", 20, True, A)])
table(s, L, 2.95, [2.3, 4.8, 4.73], [
    ["Side", "What they get", "Monetize or subsidize"],
    ["Hosts", "Free listing and room verification",
     [("SUBSIDIZE", 12, True, A), "\n", ("$29 only to reply (free if under 10% pay)", 16, False, INK)]],
    ["Renters", "Verified, date-matched rooms",
     [("MONETIZE", 12, True, A), "\n", ("$29 a year", 16, False, INK)]],
    [[("Employers", 17, True, INK), "\n", ("new", 12, False, SOFT)], "Bulk memberships + housing dashboard (who has a room, who needs help)",
     [("MONETIZE", 12, True, A), "\n", ("$29 per intern", 16, False, INK)]],
], size=16, row_h=0.85, highlight_rows=(3,))
footer(s, "Sources: SummerNest Midterm Report, Oct. 2026; INFO 6215 Week 11 activity, Vinted multi-sided platform worksheets.")
notes(s, "Aurora", "See speaker-notes.md")

# ---------- 7. Flywheel + disintermediation ----------
s = new("Multi-sided Platform", "Flywheel and Disintermediation")
steps(s, L, 1.75, CW, [
    ("1", "More verified rooms", ""),
    ("2", "More renters match", ""),
    ("3", "Hosts pay to reply", ""),
    ("4", "More hosts list  ↻ 1", ""),
], size=16)
band(s, L, 2.5, CW, 0.6, "", [("Employers speed it up: ", 16, True, A), ("a whole intern class with fixed dates", 16, False, INK)])
label(s, L, 3.4, 6.4, "Kick-start order")
table(s, L, 3.7, [2.2, 4.2], [
    ["Side", "Focus"],
    [[("1  Hosts", 15, True, INK), "\n", ("Jan to Feb", 12, False, SOFT)], "Scarce side: free listing, ambassadors"],
    [[("2  Renters", 15, True, INK), "\n", ("Feb to May", 12, False, SOFT)], "Peak search; many are our hosts"],
    [[("3  Employers", 15, True, INK), "\n", ("once rooms are live", 12, False, SOFT)], "2 to 3 via career centers"],
], size=15, row_h=0.62)
label(s, 7.55, 3.4, 5.03, "Preventing disintermediation")
bullets(s, 7.55, 3.8, 5.03, 2.6, [
    [("Charge before contact", 16, True, A), (", no commission", 16, False, INK)],
    "Contacts hidden until both are members",
    "Badge, date matching, scam reports only work here",
    "Employers renew for the dashboard",
], size=16, gap=8)
footer(s, "Sources: INFO 6215 Week 11 activity, Vinted worksheets (lever selector); SummerNest Midterm Report; SummerNest Growth slides, Dec. 2026.")
notes(s, "Aurora", "See speaker-notes.md")

# ---------- 8. Partnerships strategy ----------
s = new("Strategic Partnerships", "Who We Partner With")
table(s, L, 1.8, [2.6, 3.4, 2.4, 3.43], [
    ["Partner type", "Real company", "Model", "Why"],
    [[("School offices", 16, True, INK)], [("UW Career & Internship Center", 15, True, A), "\n", ("+ offices at our 6 schools", 13, False, SOFT)],
     [("CHANNEL", 12, True, A), "\n", ("No money", 15, False, INK)], "Trust and reach"],
    [[("ID verification", 16, True, INK)], [("Persona", 15, True, A), "\n", ("backup: Stripe Identity", 13, False, SOFT)],
     [("VENDOR", 12, True, A), "\n", ("Pay per check", 15, False, INK)], "Free startup plan. Stripe ≈ $1.50 a check"],
    [[("Renters insurance", 16, True, INK)], [("Lemonade", 15, True, A)],
     [("REFERRAL", 12, True, A)], "WA + CA, from ~$5 a month"],
], size=15, row_h=0.9)
band(s, L, 5.5, CW, 0.85, "Lemonade referral",
     [("Ask for a fee per policy. If no, a free extra.  ", 17, True, INK), ("Not in our forecast.", 17, False, INK)])
footer(s, "Sources: careers.uw.edu; withpersona.com/pricing; stripe.com/identity (US price from third-party reviews); lemonade.com/renters. Accessed Dec. 2026.")
notes(s, "Aurora", "See speaker-notes.md")

# ---------- 9. Reowno ----------
s = new("Strategic Partnerships", "Class Partner: Reowno")
box(s, L, 1.6, CW, 0.4, [([("Reowno", 16, True, INK), ("  used furniture marketplace for students in Seattle", 16, False, SOFT)], {})])
label(s, L, 2.15, 6.0, "What mattered")
table(s, L, 2.45, [3.0, 3.0], [
    ["SummerNest", "Reowno"],
    ["More hosts", "More buyers"],
    ["Feb to May visibility", "Tracking + brand control"],
], size=15, row_h=0.45, bold_first=False)
label(s, L, 4.0, 6.0, "Strategy: collaborative")
box(s, L, 4.3, 6.0, 0.45, [([("Aligned interests. We accepted all their additions.", 15, False, INK)], {})])
rect(s, L, 4.95, 6.0, 1.45, TINT)
rect(s, L, 4.95, 0.07, 1.45, ACCENT)
box(s, L + 0.25, 5.0, 5.7, 0.3, [([("WOULD NOT ACCEPT", 12, True, A)], {})])
bullets(s, L + 0.25, 5.3, 2.8, 1.0, ["Exclusivity", "Payment or revenue share"], size=14, gap=3)
bullets(s, L + 3.1, 5.3, 2.8, 1.0, ["Sharing personal data", "Term ending before May"], size=14, gap=3)
label(s, 7.25, 2.15, 5.33, "Final terms (summary)")
table(s, 7.25, 2.45, [1.45, 3.88], [
    ["Term", "Agreed"],
    ["Scope", "Seattle only"],
    ["SummerNest", "Reowno link in move-in info after a Seattle booking is confirmed"],
    ["Reowno", "Shows SummerNest to users planning a summer move or temporary relocation"],
    ["Tracking", "Referral links, monthly counts, no personal data"],
    ["Branding", "Each approves the other's wording"],
    ["Money", "None. Non-exclusive"],
    ["Term", "Jan 1 to Jun 30, 2027. 30 days' notice"],
], size=13, row_h=0.46)
footer(s, "Source: SummerNest x Reowno Final Agreed Term Sheet, Dec. 2026. Full term sheet in our Final Report.")
notes(s, "Aurora", "See speaker-notes.md")

# ---------- 10. Beyond Year 1 ----------
s = new("Growth & Commercialization", "Beyond Year 1")
table(s, L, 1.85, [3.2, 2.9, 2.9, 2.83], [
    ["", "Year 1", "Year 2", "Year 3"],
    ["City pairs", "1", "2", "3"],
    ["Schools", "6", "12", "18"],
    [[("Revenue", 17, True, A), "\n", ("rough estimate", 12, False, SOFT)], [("$30,160", 22, True, A)], [("~$60,000", 22, True, A)], [("~$90,000", 22, True, A)]],
], size=18, row_h=0.62, highlight_rows=(3,))
bullets(s, L, 4.45, CW, 1.1, [
    "+1 city pair and 6 schools a year, about $5,000 per school",
    "Leaves out employer sales and returning members (conservative)",
], size=17, gap=6)
band(s, L, 5.55, CW, 0.85, "SummerNest in one line",
     [("Every room verified in person, matched to your internship dates, for $29 a year.  ", 18, True, INK), ("Thank you!", 18, True, A)])
footer(s, "Sources: SummerNest Final Report, Dec. 2026.", ai=True)
notes(s, "Aurora", "See speaker-notes.md")

prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")

# speaker-notes.md is the source of truth for notes: copy it over the notes written above.
import runpy  # noqa: E402
runpy.run_path(str(HERE / "sync_notes.py"))

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT

BODY = 10
RIGHT = Inches(7.7)
EN = "\u2013"
IND = Inches(0.18)
LINK_COLOR = "1155CC"

d = Document()
s = d.sections[0]
s.page_width, s.page_height = Inches(8.5), Inches(11)
s.left_margin = s.right_margin = Inches(0.4)
s.top_margin = s.bottom_margin = Inches(0.35)

normal = d.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(BODY)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.line_spacing = 1.0

lb = d.styles["List Bullet"]
lb.font.name = "Calibri"
lb.font.size = Pt(BODY)
lb.paragraph_format.space_before = Pt(0)
lb.paragraph_format.space_after = Pt(0)
lb.paragraph_format.line_spacing = 1.0
lb.paragraph_format.left_indent = IND
lb.paragraph_format.first_line_indent = -IND


def add_hyperlink(paragraph, url, text, size=BODY, bold=False):
    r_id = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    if bold:
        rPr.append(OxmlElement("w:b"))
    c = OxmlElement("w:color")
    c.set(qn("w:val"), LINK_COLOR)
    rPr.append(c)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    run.append(t)
    hl.append(run)
    paragraph._p.append(hl)


def para(text="", size=BODY, bold=False, italic=False, align=None, before=0, after=0):
    p = d.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.size = Pt(size)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.0
    if align:
        p.alignment = align
    return p


def heading(text):
    p = para(text.upper(), size=12, bold=True, before=5, after=1)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "7F7F7F")
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def two_col(left, right, bold_left=True, before=1.5, italic=False):
    p = d.add_paragraph()
    p.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r1 = p.add_run(left)
    r1.bold = bold_left
    r1.italic = italic
    r1.font.size = Pt(BODY)
    r2 = p.add_run("\t" + right)
    r2.font.size = Pt(BODY)
    return p


def two_col_link(left, url, display, before=1.5):
    p = d.add_paragraph()
    p.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r1 = p.add_run(left)
    r1.bold = True
    r1.font.size = Pt(BODY)
    r2 = p.add_run("\t")
    r2.font.size = Pt(BODY)
    add_hyperlink(p, url, display, size=BODY)
    return p


def entry(name, loc):
    return two_col(name, loc, before=1.5)


def role(title, dates):
    return two_col(title, dates, bold_left=False, before=0, italic=True)


def bullet(*segments):
    p = d.add_paragraph(style="List Bullet")
    for text, bold in segments:
        r = p.add_run(text)
        r.bold = bold
        r.font.size = Pt(BODY)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    return p


para("MUKUL RAMESH", size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
cp = d.add_paragraph()
cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
cp.paragraph_format.space_before = Pt(0)
cp.paragraph_format.space_after = Pt(0)
cp.paragraph_format.line_spacing = 1.0


def ctext(s):
    r = cp.add_run(s)
    r.font.size = Pt(9)


ctext("Chicago, IL  |  (609) 480-9355  |  ")
add_hyperlink(cp, "mailto:mukulplace@gmail.com", "mukulplace@gmail.com", size=9)
ctext("  |  ")
add_hyperlink(cp, "https://www.linkedin.com/in/mukul-ramesh", "linkedin.com/in/mukul-ramesh", size=9)
ctext("  |  ")
add_hyperlink(cp, "https://github.com/MukulRamesh", "github.com/MukulRamesh", size=9)
ctext("  |  ")
add_hyperlink(cp, "https://mukulramesh.com", "mukulramesh.com", size=9)

heading("Education")
two_col("University of Chicago", "Chicago, IL", before=2)
role("MS in Applied Data Science", "September 2025 " + EN + " December 2026")
two_col("Rutgers University", "New Brunswick, NJ", before=2)
role("BA in Computer Science and Data Science (Statistics)", "September 2021 " + EN + " May 2025")
para("Minor in Cognitive Science; Magna Cum Laude", before=0.5)

heading("Experience")

entry("HERE Technologies", "Chicago, IL")
role("AI Engineering Intern", "May 2026 " + EN + " Present")
bullet(("Cut sign-localization error 32-fold", True),
       (", from 28.8 m to 0.9 m; 88% of signs now geolocate within 8 m at 39 seconds of CPU per sign.", False))
bullet(("Rewrote the school-zone routing algorithm now running in production, recovering 55% of records the legacy pipeline was discarding.", False))
bullet(("First place, HERE Chicago Geospatial Hackathon", True),
       ("; invited to the global final in Germany, top 2 worldwide among 279 entries.", False))

entry("University of Chicago IT Services", "Chicago, IL")
role("Student AI Developer", "October 2025 " + EN + " May 2026")
bullet(("Wrote the prompt-engineering guide for the university's AI transition, so staff without prompting experience could use LLM tools.", False))
bullet(("Helped build Curtis AI, an assistant that consolidated Google Drive and Box content into one searchable index.", False))
bullet(("Integrated OpenAI and Gemini APIs into the GCP and AWS back end, so the assistant could use either provider.", False))

entry("Isles, Inc.", "Trenton, NJ")
role("Software Development Intern", "June 2024 " + EN + " August 2024")
bullet(("Built a geocoding pipeline matching 488 businesses to coordinates (Google Places API + PostGIS) for downstream visualization.", False))
bullet(("Auto-labeled 1,000 street-view images in OpenCV/Python, cutting the reporting cycle 50%.", False))
bullet(("Built a real-time ARIMA air-quality dashboard in Plotly Dash, saving the management team an estimated 6 hours per week.", False))

entry("Rutgers University", "New Brunswick, NJ")
role("Software Developer", "December 2022 " + EN + " July 2023")
bullet(("Engineered a bilingual-learning game in C++/Unity; a Bayesian A/B test lifted 4-week retention 18%.", False))
bullet(("Segmented players with k-means and logistic regression into three personas that guided adaptive difficulty.", False))
bullet(("Owned the product lifecycle end to end (sprint analytics, CI/CD), shipping weekly updates with zero downtime.", False))

heading("Research")

entry("Rutgers Center for Cognitive Science", "New Brunswick, NJ")
role("IRT Research Fellow", "September 2024 " + EN + " August 2025")
bullet(("Modeled task accuracy with hierarchical Bayes at 94% posterior coverage, setting priors from a meta-analysis of 8 papers.", False))

entry("BLiNK Lab (Bilingualism: Language in Neurocognition)", "New Brunswick, NJ")
role("Research Assistant", "May 2022 " + EN + " May 2023")
bullet(("Rebuilt a 64-channel EEG pipeline in Python (MNE), recovering 33% more trials at half the preprocessing time.", False))

heading("Projects")

two_col_link("synth-street (MS capstone)", "https://github.com/MukulRamesh/synth-street", "github.com/MukulRamesh/synth-street")
bullet(("Python and shell pipeline that turns CARLA driving simulations into ", False),
       ("photorealistic video with NVIDIA Cosmos 3", True),
       (", for sim-to-real augmentation of a conditional-imitation-learning driving model.", False))
bullet(("Generated segmentation, depth, and edge conditioning maps, ran synthesis on rented GPUs, and rebuilt the training corpus from the output.", False))
bullet(("Generated 300 frames in about 52 minutes on a single GPU, 1.7x faster than an A100 at about 40% of the hourly cost.", False))

two_col_link("vast-helper", "https://github.com/MukulRamesh/vast-helper", "github.com/MukulRamesh/vast-helper")
bullet(("Python package that provisions, connects to, and tears down vast.ai GPU instances for training and batch inference. Typed and tested, with CI on GitHub Actions; MIT licensed.", False))

two_col_link("FPSCompress", "https://github.com/MukulRamesh/fpscompress", "github.com/MukulRamesh/fpscompress")
bullet(("Java mod for Minecraft that replaces loaded factory chunks with cached production rates, cutting server tick load.", False))

heading("Technical Skills")
for label, items in [
    ("Languages", "Python, SQL, Java, C++, R, C, JavaScript"),
    ("ML and AI", "PyTorch, LLM APIs (OpenAI, Gemini), agent frameworks, scikit-learn, pandas"),
    ("Cloud and infrastructure", "AWS, GCP, Docker, Linux, Git, GitHub Actions"),
    ("Data", "PostgreSQL/PostGIS, MySQL, MongoDB, Redis, Spark, Tableau"),
]:
    p = d.add_paragraph()
    r1 = p.add_run(label + ": ")
    r1.bold = True
    r1.font.size = Pt(BODY)
    r2 = p.add_run(items)
    r2.font.size = Pt(BODY)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0

import sys
import pathlib

out = sys.argv[1] if len(sys.argv) > 1 else str(
    pathlib.Path(__file__).resolve().parent.parent / "landingpage" / "assets" / "Mukul_Ramesh_Resume.docx"
)
d.save(out)
print("saved", out)

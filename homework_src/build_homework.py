"""Builds the homework assignment PDFs and copies templates, data, and solutions into docs/homework.

    python homework_src/build_homework.py

Edit problem statements in problems.py and MATLAB files in matlab/. Needs matplotlib
(for equations), pymupdf (for footer links), and Microsoft Edge (to print the PDFs).
"""
import os, re, shutil, subprocess, sys, tempfile, html
from pathlib import Path
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as MPath
import matplotlib
import pymupdf

sys.dont_write_bytecode = True
from problems import SETS, SUMMER, PROBLEMS

SRC = Path(__file__).resolve().parent
OUT = SRC.parent / "docs" / "homework"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
AUTHOR = "Jaisohn Kim"
SITE = "https://tjkim96.github.io/numerical-methods-videos/"
YOUTUBE = "https://www.youtube.com/@jaisohnkim"
LINKS = {SITE.removeprefix("https://").rstrip("/"): SITE, YOUTUBE.removeprefix("https://www."): YOUTUBE}
FOOTER = "  |  ".join([AUTHOR, *LINKS])
matplotlib.rcParams["mathtext.fontset"] = "stix"

def tex(expr, size=12):
    """An equation as inline SVG, aligned on the text baseline."""
    path = TextPath((0, 0), f"${expr}$", size=size, prop=FontProperties(family="STIXGeneral"))
    d, box = [], path.get_extents()
    codes = {MPath.MOVETO: "M", MPath.LINETO: "L", MPath.CURVE3: "Q", MPath.CURVE4: "C"}
    for pts, code in path.iter_segments(simplify=False, curves=True):
        if code == MPath.CLOSEPOLY:
            d.append("Z")
        else:
            d.append(codes[code] + " ".join(f"{pts[i]:.2f} {-pts[i+1]:.2f}" for i in range(0, len(pts), 2)))
    w, h = box.x1 - min(box.x0, 0) + 0.5, box.y1 - box.y0
    return (f'<svg class="m" width="{w:.2f}pt" height="{h:.2f}pt" viewBox="0 {-box.y1:.2f} {w:.2f} {h:.2f}" '
            f'style="vertical-align:{box.y0:.2f}pt"><path d="{"".join(d)}"/></svg>')

def render(text):
    """$$...$$ becomes a centred equation, $...$ inline math, `...` code."""
    text = re.sub(r"\$\$(.+?)\$\$", lambda m: f'<div class="eq">{tex(m[1], 13)}</div>', text, flags=re.S)
    text = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", lambda m: tex(m[1]), text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text.replace(r"\$", "$")

CSS = """
@page{size:Letter;margin:1in;
  @top-left{content:"Numerical Methods";font:11pt "Times New Roman";}
  @top-right{content:"%s";font:11pt "Times New Roman";}
  @bottom-left{content:"FOOTER_TEXT";font:9pt "Times New Roman";white-space:pre;}
  @bottom-right{content:counter(page);font:11pt "Times New Roman";}}
body{font:11.5pt/1.3 "Times New Roman",serif;margin:0;color:#000;}
h1{font-size:15pt;text-align:center;text-decoration:underline;margin:6pt 0 22pt;}
h2{font:bold 12.5pt Arial,sans-serif;margin:18pt 0 4pt;}
h3{font-size:11.5pt;font-style:italic;margin:18pt 0 6pt;break-after:avoid;}
h4{font-size:11.5pt;text-decoration:underline;margin:12pt 0 4pt;break-after:avoid;}
p{margin:0 0 8pt;} ol,ul{margin:0 0 8pt;padding-left:28pt;} li{margin-bottom:3pt;}
ol ol{list-style:lower-alpha;}
code{font:10pt "Courier New",monospace;}
pre{font:9.5pt "Courier New",monospace;border:1px solid #999;padding:8pt;text-align:center;break-inside:avoid;}
table{border-collapse:collapse;margin:8pt auto 12pt;break-inside:avoid;}
td,th{border:1px solid #000;padding:2pt 9pt;text-align:center;}
.eq{text-align:center;margin:8pt 0;} svg.m{fill:#000;overflow:visible;}
figure{margin:8pt 0 12pt;text-align:center;break-inside:avoid;} figcaption{font-style:italic;margin-top:4pt;}
.answers{break-before:page;}
.mx{display:inline-table;margin:0 2pt;vertical-align:middle;border-left:1px solid #000;border-right:1px solid #000;
  padding:0;background:linear-gradient(#000,#000) 0 0/4px 1px,linear-gradient(#000,#000) 100% 0/4px 1px,
  linear-gradient(#000,#000) 0 100%/4px 1px,linear-gradient(#000,#000) 100% 100%/4px 1px;background-repeat:no-repeat;}
.mx td{border:0;padding:0 5pt;}
.row{text-align:center;margin:8pt 0;}
"""

INTRO = """<h2>Instructions</h2>
<p>Complete all problems in MATLAB unless a problem says to work by hand. Answers to analysis questions can be
written as MATLAB comments, or printed with <code>fprintf()</code> or <code>disp()</code>. Label every plot
(title, axis labels with units, and a legend when there is more than one data set). Publish each script to PDF
when finished.</p>
<h2>Checking Your Work</h2>
<p>This is a self-study course, so there is nothing to submit and there is no deadline. Download the starter
templates and data files from the course website into your MATLAB working folder. Try each problem, check the
Partial Answers at the end, and only then open the posted solutions.</p>"""

def document(title, right, keys):
    body = [f"<h1>{html.escape(title)}</h1>", INTRO]
    answers = []
    for i, key in enumerate(keys, 1):
        p = PROBLEMS[key]
        body.append(f"<h3>{i}) {p['title']}</h3>\n{p['body']}")
        if p.get("files"):
            names = ", ".join(f"<code>{f}</code>" for f in p["files"])
            body.append(f"<p><b>Files:</b> {names}</p>")
        if p.get("answers"):
            answers.append(f"<h3>{i}) {p['title']}</h3>\n{p['answers']}")
    if answers:
        body.append('<div class="answers"><h2>Partial Answers</h2>' + "".join(answers) + "</div>")
    page = f'<!DOCTYPE html><meta charset="utf-8"><title>{title}</title><style>{CSS.replace("%s", right).replace("FOOTER_TEXT", FOOTER)}</style>' + render("".join(body))
    return page

def to_pdf(page, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "a.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp}/profile", f"--print-to-pdf={target}", src.as_uri()],
                       check=True, capture_output=True, timeout=120)
    assert target.exists(), target
    add_links(target)

def add_links(target):
    """Edge cannot put links in page margins, so make the footer addresses clickable here."""
    with pymupdf.open(target) as doc:
        for page in doc:
            for text, url in LINKS.items():
                boxes = [r for r in page.search_for(text) if r.y0 > page.rect.height - 72]
                assert boxes, (target.name, text)
                page.insert_link({"kind": pymupdf.LINK_URI, "from": boxes[0], "uri": url})
        doc.saveIncr()

def main():
    (OUT / "solutions").mkdir(parents=True, exist_ok=True)
    for p in PROBLEMS.values():
        for f in p.get("files", []):
            source = SRC / ("matlab" if f.endswith("_Template.m") else "data") / f
            shutil.copyfile(source, OUT / f)
        for f in p["solutions"]:
            shutil.copyfile(SRC / "matlab" / f, OUT / "solutions" / f)
    for week, (topic, keys) in SETS.items():
        to_pdf(document(f"Homework {week}: {topic}", "15-Week Schedule", keys), OUT / f"15-week-hw{week}.pdf")
    for n, weeks in SUMMER.items():
        topic = SUMMER_TOPICS[n]
        keys = [k for w in weeks for k in SETS[w][1]]
        to_pdf(document(f"Homework {n}: {topic}", "6-Week Schedule", keys), OUT / f"6-week-hw{n}.pdf")
    print("Built", len(SETS) + len(SUMMER), "assignment PDFs")

SUMMER_TOPICS = {1: "MATLAB Fundamentals and Flow Control", 2: "Functions, Modeling, and Errors",
                 3: "Linear Algebra and Curve Fitting", 4: "Root Finding",
                 5: "Numerical Calculus and Phase Portraits", 6: "Ordinary Differential Equations"}

if __name__ == "__main__":
    main()

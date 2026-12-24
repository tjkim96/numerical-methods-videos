# -*- coding: utf-8 -*-
"""
Generates the static ME 2004 (Numerical Methods) course-mirror website
from structured data transcribed from "Canvas Shell Su22.docx".

Run: python build_site.py
Outputs into ./docs (GitHub Pages can serve straight from /docs).
"""
import os, re, html, json
from urllib.parse import quote

OUT = os.path.join(os.path.dirname(__file__), "docs")
CHANNEL = "https://www.youtube.com/@jaisohnkim"

# Video IDs confirmed directly from the "ME 2004 Videos" YouTube course
# (https://www.youtube.com/playlist?list=PLJjf2IxsyffaHqKUdyABeMzQGthEzYkaT)
KNOWN = {
    "Annually Compounded Interest (1/3)": "OAiG-dX6dcQ",
    "Annually Compounded Interest (2/3)": "dzzYXya9s64",
    "Annually Compounded Interest (3/3)": "PMoi8QR-fDs",
    "Change Maker (1/3)": "pFCVttATL50",
    "Change Maker (2/3)": "pZDU1fHA4OA",
    "Change Maker (3/3)": "OWD5sttUU88",
    "Projectile Velocity (1/2)": "QiqcFKPIwWQ",
    "Projectile Velocity (2/2)": "LXTBGlS3KBM",
    "Repetition Structures (1/3)": "B4xDHuwgyvs",
    "Repetition Structures (2/3)": "1Nbu6rU4VEQ",
    "Repetition Structures (3/3)": "YUBkeC8fchw",
    "Relational Operators (1/2)": "_RPRt4Dxlm8",
    "Relational Operators (2/2)": "Z_kzlvlARck",
    "Logical Operators (1/2)": "lLunlQi5QA8",
    "Logical Operators (2/2)": "2IUnjWjjw1o",
    "If Statements": "nhtbycofPCc",
    "Software Development Process": "9mIsWGLMF4Y",
    "Physical Processes & Mathematical Modeling": "bHg7_d_D0_8",
    "Numerical Errors (1/2)": "b1CFNSR3f40",
    "Numerical Errors (2/2)": "03Lg60MTSdM",
    # Confirmed by Jaisohn (from unconfirmed_videos.md):
    "Tips for Success": "xTyHBlfpBPI",
    "What is ME 2004?": "2wmRbFlLDec",
    "Matrix Terminology Review": "OwTsm3aCQMY",
    "MATLAB Environment, Script Files, and Publishing": "qx6NQAIx7-Y",
    "MATLAB Basics": "mw-zAnGnEsM",
    "The fprintf() Command": "P0X3iDqHYRw",
    "Plotting": "1bgfMs_44NE",
    "Bell Curve": "mWJWb-uBwaU",
    "Hookian Springs": "1RgVqHmqwZo",
    "RLC Circuit": "X4wmyrQUi-8",
    "Manning's Equation": "Q2Qkd1mnGAc",
    "MATLAB Grader Overview": "WHYLlmw4wO8",
    "Function .m Files (1/2)": "uLVJNrlBW5Y",
    "Function .m Files (2/2)": "dxRRl6Yh8-c",
    "Anonymous Functions (1/2)": "qHTfGIqK04k",
    "Anonymous Functions (2/2)": "KRb4Oetbkq4",
    "Lateral Acceleration of a Vehicle (1/2)": "3m1gJ-L7dHo",
    "Lateral Acceleration of a Vehicle (2/2)": "qY0aqMuFT3c",
    "Unit Step Function (1/2)": "G3txcntNZWQ",
    "Unit Step Function (2/2)": "U5Jx2N0ezG4",
    "Linear Algebra Intro": "JJgJZzDawNo",
    "Solving Linear Algebra Problems in MATLAB": "P1NyusxiLEY",
    "Existence and Uniqueness of Solutions": "lI9g9rwwRtg",
    "Rope Tension (1/2)": "MRPWcAlhHAs",
    "Rope Tension (2/2)": "9IkSMr9ivPc",
    "Wheatstone Bridge (1/2)": "THIdS9IW714",
    "Wheatstone Bridge (2/2)": "nZOg15CLsWk",
    "Column Elongation": "Ys1DgXpQgd4",
    "Traffic Network (1/2)": "HgdSAe8tqNs",
    "Traffic Network (2/2)": "A5AvITOu5jE",
    "Matrix Inverse": "xN8TOBw2nGg",
    "Vector/Matrix Norms": "y0AjJeeWoNM",
    "Reactor Concentrations": "OvQBZ7JB49c",
    "Truss (1/2)": "qlB3zagYYR8",
    "Truss (2/2)": "NxTFpE16Fzk",
    "Curve Fitting (1/2)": "nBqCxq3Kp3g",
    "Curve Fitting (2/2)": "7oa-XQ5IK6I",
    "Charles's Law": "ZG2EIxMLyzY",
    "Nonlinear Regression": "NE4zAVloQPI",
    "RC Circuit": "pPDnvHlziQM",
    "Animal Metabolism": "m5b-xEbpuiI",
    "Nonlinear Regression Example 3": "zeHw9t_uHh4",
    "Polynomial Regression Example": "LOUYI84mog0",
    "Linear Interpolation (1/2)": "Yrvch1CEEtk",
    "Linear Interpolation (2/2)": "eV_JDYaW9Jo",
    "Steam Table Interpolation": "pY11wvM5i3o",
    "Root Finding Introduction": "UovsP6ACfJQ",
    "Root Finding: Graphical Method": "wGakH9DmmZU",
    "Bisection Method": "Njyro3rv0XE",
    "Manual Iterations of the Bisection Method": "2Va6bcNQ-6A",
    "MATLAB Implementation of the Bisection Method": "qBZoadV3v2o",
    "Critical Channel Depth": "Zq-jTyxsWqc",
    "Newton-Raphson Method": "Cavm4RduP80",
    "Manual Iterations of the Newton-Raphson Method": "MOineRasURA",
    "MATLAB Implementation of the Newton-Raphson Method": "nW6tkLhBiIQ",
    "ODE Fixed Points": "DbZYXtFMV50",
    "The fzero() Function": "e9SRGH-u_2g",
    "Redlich–Kwong Equation": "2pnTsHo2qSM",
    "Population Study": "aGTYUodsz0g",
    "Moody Diagram (1/2)": "B5aHPHHZWbE",
    "Moody Diagram (2/2)": "SOq6UllvA1c",
    "Numerical Differentiation": "CcDY8I9z2us",
    "Stopping Distances": "-2GGYsdim1A",
    "Vehicle Pitch Rate (1/2)": "IMYsqbV4CEg",
    "Vehicle Pitch Rate (2/2)": "JHtjmvLTGR4",
    "Numerical Differentiation: Step Size Exploration": "e5JsPcfEC9s",
    "Integration Review": "eeW88rkKBD0",
    "Step/Delta Integrals": "bneVK6GBBxE",
    "Pulse Function (1/2)": "PFDM-bwjq-s",
    "Pulse Function (2/2)": "Ta_LFoBSrQ0",
    "Trapezoidal Rule Review": "OuvMKQGCIBc",
    "Trapezoidal Rule Demo": "q9FxdW0tIDE",
    "Shear/Moment Diagrams": "FV_fAFvwKwk",
    "Mechanical Work": "C-6f8klg_n8",
    "Space-Time Diagrams": "CgSjAtgx_Lk",
    "ODEs Introduction": "obpHjzM4vxs",
    "1st Order ODEs Overview": "gA7WfmAiyX0",
    "Sketching Phase Portraits and Anticipated Solutions (1/3)": "dnmNhx7sJ5g",
    "Sketching Phase Portraits and Anticipated Solutions (2/3)": "lSVQUod8QOU",
    "Sketching Phase Portraits and Anticipated Solutions (3/3)": "UGHyO2brTcw",
    "The ode45() Function": "2kaERUM27NM",
    "Skydiver (1/2)": "HkWPMrqjsBU",
    "Skydiver (2/2)": "IIth5JFIlHs",
    "Population Model (1/2)": "KVDGSkkPTMs",
    "Population Model (2/2)": "cmMDewgmtwM",
    "Lumped Thermal Mass (1/2)": "Nn76G7HN3v0",
    "Lumped Thermal Mass (2/2)": "EeeNJ5rEYdE",
}

def video_link(title, note=None):
    """Return (href, is_direct) for a lecture video title."""
    key = title.strip()
    if key in KNOWN:
        return f"https://www.youtube.com/watch?v={KNOWN[key]}", True
    q = quote(title)
    return f"{CHANNEL}/search?query={q}", False

# ---------------------------------------------------------------------------
# Structured schedule data (transcribed from Canvas Shell Su22.docx images).
# Calendar dates and textbook (Vick) readings have been intentionally
# omitted -- only weekday order, topics, readings, and lecture videos remain.
# ---------------------------------------------------------------------------
def zero(label, page):
    """Zero to MATLAB reading, linked to the page where it starts."""
    return (f"Zero to MATLAB, {label}", f"readings/zero-to-matlab.pdf#page={page}")

def young(lecture, title, note=""):
    """Young & Mohlenkamp lecture (one PDF per lecture)."""
    return (f"Young & Mohlenkamp, Lecture {lecture}: {title}{note}",
            f"readings/young-mohlenkamp-lecture{lecture}.pdf")

WEEKS = [
  dict(
    num=1,
    blurb="""The first week of class is dedicated to reviewing MATLAB fundamentals. We're operating under
    the assumption that everyone has at least some prior MATLAB experience. Wednesday's videos introduce
    the course. Thursday's videos contain examples covering various facets of MATLAB (plotting, working
    with vectors, etc.). Friday's videos cover flow control.""",
    days=[
      dict(date="Wednesday",
        readings=[('Crimes Against Matrices (PDF)', 'readings/crimes-against-matrices.pdf'), 
                  zero("Ch 2–3: The Basics, Algorithms I (pp. 9–38)", 9)],
        lectures=["Tips for Success", "What is ME 2004?", "Matrix Terminology Review",
                   "MATLAB Environment, Script Files, and Publishing"],
        duration="35:09"),
      dict(date="Thursday",
        readings=[zero("Sec 4.2–4.5: Arrays, Indexing, and the Colon Operator (pp. 40–45)", 40),
                  zero("Sec 6.1: Indexing in Two Dimensions (pp. 75–76)", 75),
                  zero("Sec 10.1–10.4: Array Operations (pp. 109–111)", 109),
                  zero("Sec 7.1–7.2: Strings and fprintf (pp. 85–91)", 85),
                  zero("Sec 4.11: Plot Formatting (pp. 54–56)", 54)],
        lectures=["MATLAB Basics", "The fprintf() Command", "Plotting", "Bell Curve", "Hookian Springs",
                   "RLC Circuit", "Manning's Equation"],
        duration="1:11:45"),
      dict(date="Friday",
        readings=[zero("Sec 4.1 and 4.6–4.10: for Loops (pp. 39–40 and 45–54)", 39),
                  zero("Ch 5: Logical Operations (pp. 61–73)", 61),
                  zero("Sec 6.2–6.5: Nested Loops (pp. 76–84)", 76),
                  zero("Sec 10.5: Logical Indexing (pp. 111–112)", 111),
                  ("while loop, MATLAB documentation", "https://www.mathworks.com/help/matlab/ref/while.html")],
        lectures=["Relational Operators (1/2)", "Relational Operators (2/2)", "Logical Operators (1/2)",
                   "Logical Operators (2/2)", "If Statements", "Repetition Structures (1/3)",
                   "Repetition Structures (2/3)", "Repetition Structures (3/3)", "MATLAB Grader Overview"],
        duration="1:03:07"),
    ]),
  dict(
    num=2,
    blurb="""This week's content builds on your MATLAB foundation. Monday's videos introduce anonymous
    functions and function .m-files. Wednesday's videos cover the Unit Step Function, arguably one of the
    most important functions in all of engineering — the first two are given by Dr. Brian Vick, a ME
    professor at VT and the godfather of this course. Thursday's lectures take a step back from coding and
    examine the big picture: why mathematical modeling is important.
    Friday's videos cover numerical errors, used extensively starting in Week 4.""",
    days=[
      dict(date="Monday",
        readings=[zero("Ch 8: Functions (pp. 93–99)", 93),
                  young(2, "Matlab Programs"),
                  ("Anonymous functions, MATLAB documentation", "https://www.mathworks.com/help/matlab/matlab_prog/anonymous-functions.html")],
        lectures=["Function .m Files (1/2)", "Function .m Files (2/2)", "Anonymous Functions (1/2)",
                   "Anonymous Functions (2/2)", "Software Development Process"],
        duration="56:18"),
      dict(date="Tuesday",
        lectures=["Lateral Acceleration of a Vehicle (1/2)", "Lateral Acceleration of a Vehicle (2/2)",
                   "Change Maker (1/3)", "Change Maker (2/3)", "Change Maker (3/3)",
                   "Annually Compounded Interest (1/3)", "Annually Compounded Interest (2/3)",
                   "Annually Compounded Interest (3/3)"],
        duration="1:03:28"),
      dict(date="Wednesday",
        readings=[('heaviside() MATLAB documentation', 'https://www.mathworks.com/help/symbolic/sym.heaviside.html'),
                   ('Heaviside/Unit Step Function, Wikipedia (optional)', 'https://en.wikipedia.org/wiki/Heaviside_step_function')],
        lectures=["Unit Step Function (1/2)", "Unit Step Function (2/2)", "Projectile Velocity (1/2)",
                   "Projectile Velocity (2/2)"],
        duration="1:06:32"),
      dict(date="Thursday",
        readings=[zero("Sec 2.7, 4.13, 5.8, and 8.4: Common Errors (pp. 26, 56, 72, and 98)", 26),
                  ('Techniques for Debugging MATLAB M-files, PDF (optional)', 'readings/debugging-matlab-m-files.pdf')],
        lectures=["Physical Processes & Mathematical Modeling"],
        duration="47:14"),
      dict(date="Friday",
        lectures=["Numerical Errors (1/2)", "Numerical Errors (2/2)"],
        duration="27:46"),
    ]),
  dict(
    num=3,
    blurb="""This week is dedicated to Linear Algebra — arguably the most important numerical methods
    topic. Monday reviews concepts from a Linear Algebra math course plus introductory examples; Tuesday
    covers more complex examples; Wednesday introduces the Matrix Inverse and Vector/Matrix norms.
    Thursday we switch gears to Curve Fitting, an application of Linear Algebra, and Friday covers
    Nonlinear Regression and 1D Linear Interpolation. The Midterm Exam follows on the next Monday and
    covers everything through this Friday's class.""",
    days=[
      dict(date="Monday",
        lectures=["Linear Algebra Intro", "Solving Linear Algebra Problems in MATLAB",
                   "Existence and Uniqueness of Solutions", "Rope Tension (1/2)", "Rope Tension (2/2)"],
        duration="42:15"),
      dict(date="Tuesday",
        lectures=["Wheatstone Bridge (1/2)", "Wheatstone Bridge (2/2)", "Column Elongation",
                   "Traffic Network (1/2)", "Traffic Network (2/2)"],
        duration="59:01"),
      dict(date="Wednesday",
        lectures=["Matrix Inverse", "Vector/Matrix Norms", "Reactor Concentrations", "Truss (1/2)",
                   "Truss (2/2)"],
        duration="54:26"),
      dict(date="Thursday",
        readings=[young(20, "Least Squares Fitting", ' (only up to the "Drag coefficients" section)'),
                  zero("Sec 11.2: Fitting Data (pp. 113–114)", 113),
                   ('fit() MATLAB documentation', 'https://www.mathworks.com/help/curvefit/fit.html'), ('fit() postprocessing (read coeffvalues() and plot() docs)', 'https://www.mathworks.com/help/curvefit/fit-postprocessing.html')],
        lectures=["Curve Fitting (1/2)", "Curve Fitting (2/2)", "Charles's Law"],
        duration="1:15:32"),
      dict(date="Friday",
        readings=[('List of library models for curve/surface fitting', 'https://www.mathworks.com/help/curvefit/list-of-library-models-for-curve-and-surface-fitting.html'),
                   young(20, "Least Squares Fitting", ' ("Drag coefficients" section and Exercise 20.2)'),
                   zero("Sec 11.3: Nonlinear Data (p. 115)", 115),
                   ('Linear Interpolation, Westerink, University of Notre Dame (PDF)', 'readings/linear-interpolation-westerink.pdf'),
                   ('interp1() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/double.interp1.html')],
        lectures=["Nonlinear Regression", "RC Circuit", "Animal Metabolism",
                   "Nonlinear Regression Example 3", "Polynomial Regression Example",
                   "Linear Interpolation (1/2)", "Linear Interpolation (2/2)", "Steam Table Interpolation"],
        duration="53:48"),
    ],
    callout="The Midterm Exam is the following Monday — it covers everything from the first day of class "
            "up to and including this Friday's class."),
  dict(
    num=4,
    blurb="""Last week we learned about Linear Algebra. This week we learn about Nonlinear Algebra, a.k.a.
    Root Finding — how to solve equations that cannot (or cannot easily) be linearized. Tuesday introduces
    the Graphical and Bisection Methods, Wednesday introduces Newton-Raphson, and Thursday introduces
    MATLAB's built-in solver fzero().""",
    callout="The Midterm Exam is Monday! It covers everything through last Friday's class.",
    days=[
      dict(date="Monday",
        note="Midterm Exam. These files are from Spring 2024, when the course ran at a slower pace: "
             "\"Weeks 1-6\" in them match Week 1 through Wednesday of Week 3 here, so Curve Fitting and "
             "Interpolation are not covered. Ignore the dates, rooms, and Canvas instructions.",
        files=[
          ("📝 Start here", [
            ("Midterm Exam Guidelines (PDF)", "exams/midterm/midterm-guidelines.pdf"),
            ("Study Guide (PDF)", "exams/midterm/midterm-study-guide.pdf")]),
          ("📝 Practice exam (Sampler)", [
            ("Sampler, Parts 1 and 2 (PDF)", "exams/midterm/midterm-sampler.pdf"),
            ("SquarerootDriver_Lastname.m (starter code, Part 2 Problem 1)", "exams/midterm/SquarerootDriver_Lastname.m")]),
          ("📝 Midterm Exam", [
            ("Part 1: pencil and paper, 50 minutes (PDF)", "exams/midterm/midterm-part-1.pdf"),
            ("Part 2: MATLAB, 75 minutes (PDF)", "exams/midterm/midterm-part-2.pdf"),
            ("Markov_Lastname.m (starter code, Part 2 Problem 1)", "exams/midterm/Markov_Lastname.m"),
            ("PlaneDriver_Lastname.m (starter code, Part 2 Problem 2)", "exams/midterm/PlaneDriver_Lastname.m")]),
        ],
        solutions=[
          ("Practice exam (Sampler)", [
            ("Part 1 solution (PDF)", "exams/midterm/solutions/midterm-sampler-part-1-solution.pdf"),
            ("SquarerootDriver_Solution.m (Part 2 Problem 1)", "exams/midterm/solutions/SquarerootDriver_Solution.m"),
            ("MassSpring_Solution.m (Part 2 Problem 2)", "exams/midterm/solutions/MassSpring_Solution.m")]),
          ("Midterm Exam", [
            ("Part 1 solution (PDF)", "exams/midterm/solutions/midterm-part-1-solution.pdf"),
            ("Part 2 grading rubric (PDF)", "exams/midterm/solutions/midterm-part-2-rubric.pdf"),
            ("Markov_Solution.m (Part 2 Problem 1)", "exams/midterm/solutions/Markov_Solution.m"),
            ("PlaneDriver_Solution.m (Part 2 Problem 2)", "exams/midterm/solutions/PlaneDriver_Solution.m")]),
        ]),
      dict(date="Tuesday",
        readings=[young(5, "The Bisection Method and Locating Roots")],
        lectures=["Root Finding Introduction", "Root Finding: Graphical Method", "Bisection Method",
                   "Manual Iterations of the Bisection Method",
                   "MATLAB Implementation of the Bisection Method", "Critical Channel Depth"],
        duration="42:44"),
      dict(date="Wednesday",
        readings=[young(3, "Newton's Method and Loops"),
                  young(4, "Controlling Error and Conditional Statements")],
        lectures=["Newton-Raphson Method", "Manual Iterations of the Newton-Raphson Method",
                   "MATLAB Implementation of the Newton-Raphson Method", "ODE Fixed Points"],
        duration="23:24"),
      dict(date="Thursday", readings=[('fzero() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/fzero.html')],
        lectures=["The fzero() Function", "Redlich–Kwong Equation", "Population Study"],
        duration="25:40"),
      dict(date="Friday", readings=[('Moody chart, Wikipedia (optional)', 'https://en.wikipedia.org/wiki/Moody_chart')],
        lectures=["Moody Diagram (1/2)", "Moody Diagram (2/2)"], duration="1:02:16"),
    ]),
  dict(
    num=5,
    blurb="""We switch gears to Numerical Differentiation and Integration. Monday covers Numerical
    Differentiation; Tuesday reviews the Unit Step Function and covers the Unit Pulse and Delta Function;
    Wednesday covers the Trapezoid Rule (and its variants), concluding the Calculus unit. Friday begins the
    final unit of the course: ODEs, starting with 1st order ODEs and sketching phase portraits.""",
    days=[
      dict(date="Monday", readings=[young(27, "Numerical Differentiation", ' (skip the "Partial Derivatives" section)')],
        lectures=["Numerical Differentiation", "Stopping Distances", "Vehicle Pitch Rate (1/2)",
                   "Vehicle Pitch Rate (2/2)", "Numerical Differentiation: Step Size Exploration"],
        duration="51:59"),
      dict(date="Tuesday",
        lectures=["Integration Review", "Step/Delta Integrals", "Pulse Function (1/2)",
                   "Pulse Function (2/2)"],
        duration="58:06"),
      dict(date="Wednesday",
        readings=[young(21, "Integration: Left, Right and Trapezoid Rules"),
                   ('trapz() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/trapz.html'),
                   ('cumtrapz() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/cumtrapz.html'),
                   ('integral() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/integral.html')],
        lectures=["Trapezoidal Rule Review", "Trapezoidal Rule Demo", "Shear/Moment Diagrams",
                   "Mechanical Work", "Space-Time Diagrams"],
        duration="45:56"),
      dict(date="Friday",
        lectures=["ODEs Introduction", "1st Order ODEs Overview",
                   "Sketching Phase Portraits and Anticipated Solutions (1/3)",
                   "Sketching Phase Portraits and Anticipated Solutions (2/3)",
                   "Sketching Phase Portraits and Anticipated Solutions (3/3)"],
        duration="1:00:03"),
    ]),
  dict(
    num=6,
    blurb="""We finish ODEs by solving them numerically with MATLAB's built-in solver ode45(). The course
    wraps up with the Final Exam.""",
    days=[
      dict(date="Monday",
        readings=[('ode45() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/ode45.html'),
                   ('Summary of ODE options, MATLAB documentation', 'https://www.mathworks.com/help/matlab/math/summary-of-ode-options.html')],
        lectures=["The ode45() Function", "Skydiver (1/2)", "Skydiver (2/2)", "Population Model (1/2)",
                   "Population Model (2/2)", "Lumped Thermal Mass (1/2)", "Lumped Thermal Mass (2/2)"],
        duration="56:49"),
      dict(date="Tuesday",
        readings=[young(29, "Reduction of Higher Order Equations to Systems"),
                   ('A brief introduction to using ode45 in MATLAB, PDF (optional)', 'readings/intro-to-ode45-berkeley.pdf')]),
      dict(date="Friday", note="Final Exam. A sample Final Exam will be posted here."),
    ]),
]

TOTAL_WEEKS = len(WEEKS)

# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------
def esc(s): return html.escape(s, quote=True)

NAV_LINKS = [("index.html", "Home")] + \
            [(f"week{w['num']}.html", f"Week {w['num']}") for w in WEEKS]

def page_shell(title, active, body, description=""):
    nav_html = "\n".join(
        f'      <a href="{href}" class="{"active" if href == active else ""}">{label}</a>'
        for href, label in NAV_LINKS
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)} · Numerical Methods (ME 2004)</title>
<meta name="description" content="{esc(description)}">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="data:,">
<script src="assets/progress.js" defer></script>
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">Numerical&nbsp;Methods <span>· ME 2004 video course</span></a>
    <nav>
{nav_html}
      <a href="{CHANNEL}/videos" target="_blank" rel="noopener">YouTube ↗</a>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>Lecture videos by Jaisohn Kim — <a href="{CHANNEL}" target="_blank" rel="noopener">youtube.com/@jaisohnkim</a>.
    This site is an unofficial, learner-facing mirror of the Canvas course shell for
    <em>Engineering Analysis: Numerical Methods</em>, built so anyone can follow the lectures in order.</p>
  </div>
</footer>
</body>
</html>
"""

def checkbox(item_id, label):
    return f'<input type="checkbox" data-id="{esc(item_id)}" aria-label="Completed: {esc(label)}">'

def video_id(title):
    return "v:" + KNOWN.get(title.strip(), title.strip())

def reading_id(week, reading):
    text = reading if isinstance(reading, str) else reading[0]
    return f"r:{week}:{text}"

def week_ids(w):
    ids = []
    for d in w["days"]:
        ids += [reading_id(w["num"], r) for r in d.get("readings", [])]
        ids += [video_id(t) for t in d.get("lectures", [])]
    return ids

def render_reading(week, reading):
    text, url = (reading, None) if isinstance(reading, str) else reading
    body = f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(text)}</a>' if url else f'<span>{esc(text)}</span>'
    return f'<li>{checkbox(reading_id(week, reading), text)}{body}</li>'

def render_video_list(titles):
    items = []
    for t in titles:
        href, direct = video_link(t)
        cls = "" if direct else " class=\"search\""
        title_attr = "" if direct else ' title="Opens a search for this exact lecture title on the channel"'
        items.append(f'<li>{checkbox(video_id(t), t)}<a href="{href}"{cls}{title_attr} target="_blank" rel="noopener">▶ {esc(t)}</a></li>')
    return "<ul class=\"videos\">\n" + "\n".join(items) + "\n</ul>"

def render_files(groups):
    """Headed lists of downloadable files. .m files download; PDFs open in a new tab."""
    parts = []
    for heading, files in groups:
        parts.append(f'<div class="col files"><h4>{esc(heading)}</h4><ul>')
        for text, url in files:
            attrs = "download" if url.endswith(".m") else 'target="_blank" rel="noopener"'
            parts.append(f'<li><a href="{esc(url)}" {attrs}>{esc(text)}</a></li>')
        parts.append('</ul></div>')
    return "\n".join(parts)

def render_day(week, day):
    parts = ['<article class="day">', f'<h3>{esc(day["date"])}</h3>']
    if day.get("note"):
        parts.append(f'<p class="note">{esc(day["note"])}</p>')
    if day.get("files"):
        parts.append(render_files(day["files"]))
    if day.get("solutions"):
        parts.append('<details class="solutions"><summary>Show solutions</summary>')
        parts.append(render_files(day["solutions"]))
        parts.append('</details>')
    if day.get("readings"):
        parts.append('<div class="col readings"><h4>📚 Readings</h4><ul>')
        parts += [render_reading(week, r) for r in day["readings"]]
        parts.append('</ul></div>')
    if day.get("lectures"):
        dur = f' <span class="dur">({esc(day["duration"])})</span>' if day.get("duration") else ""
        parts.append(f'<div class="col lectures"><h4>🎬 Lectures{dur}</h4>')
        parts.append(render_video_list(day["lectures"]))
        parts.append('</div>')
    parts.append('</article>')
    return "\n".join(parts)

def render_week(w):
    prev = f'<a href="week{w["num"]-1}.html" class="prevnext">← Week {w["num"]-1}</a>' if w["num"] > 1 else '<span></span>'
    nextw = f'<a href="week{w["num"]+1}.html" class="prevnext">Week {w["num"]+1} →</a>' if w["num"] < TOTAL_WEEKS else '<span></span>'
    callout = f'<p class="callout">⚠️ {esc(w["callout"])}</p>' if w.get("callout") else ""
    days_html = "\n".join(render_day(w["num"], d) for d in w["days"])
    body = f"""
<div class="weeknav">{prev}<h1>Week {w['num']}</h1>{nextw}</div>
<p class="blurb">{esc(w['blurb']).strip()}</p>
{callout}
<p class="progress" data-page-progress></p>
<div class="days">
{days_html}
</div>
<div class="weeknav bottom">{prev}{nextw}</div>
"""
    return page_shell(f"Week {w['num']}", f"week{w['num']}.html", body,
                       description=f"Week {w['num']} reading and lecture schedule for ME 2004.")

def render_index():
    cards = []
    for w in WEEKS:
        cards.append(f"""
        <a class="weekcard" href="week{w['num']}.html">
          <h3>Week {w['num']}</h3>
          <p class="progress" data-ids="{esc(json.dumps(week_ids(w)))}"></p>
        </a>""")
    body = f"""
<section class="hero">
  <h1>Numerical Methods Video Lectures</h1>
  <p class="lede">This site provides an organized video guide for ME 2004: Engineering Analysis Using Numerical Methods at Virginia Tech.
  Use the outline below to see the recommended viewing sequence and where each video fits within the progression of the course.

The schedule reflects the course as it was taught during a 6-week summer session. More recent versions of ME 2004 may use a different schedule, topic sequence, or set of materials, so current students should follow their instructor's guidance.</p>
  <p>Every lecture links out to Jaisohn's YouTube channel,
     <a href="{CHANNEL}" target="_blank" rel="noopener">@jaisohnkim</a>, which hosts the full video library
     of MATLAB and numerical-methods tutorials.</p>
</section>

<section>
  <h2>How to use this site</h2>
  <ol class="howto">
    <li>For each day, do the listed <strong>Readings</strong> first, then watch the <strong>lectures</strong>
        in order. Most videos are split into short sequences.</li>
    <li>The schedule is a suggestion, not a strict deadline. Pace yourself across the week.</li>
    <li>Check off each reading and video as you finish it. Your progress is saved in this browser only,
        so it does not follow you to another device.</li>
  </ol>
</section>

<section>
  <h2>Textbooks</h2>
  <p>The textbook readings come from two free, openly licensed books. The copies here are unmodified.</p>
  <ul class="howto">
    <li><a href="https://open.oregonstate.education/matlab/" target="_blank" rel="noopener">Zero to MATLAB</a>
        by Adam L. Lambert, licensed under
        <a href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank" rel="noopener">CC BY-NC 4.0</a>.</li>
    <li><a href="http://www.ohiouniversityfaculty.com/youngt/IntNumMeth/" target="_blank" rel="noopener">Introduction
        to Numerical Methods and Matlab Programming for Engineers</a> by Todd Young and Martin J. Mohlenkamp,
        licensed under
        <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>.</li>
  </ul>
</section>

<section>
  <h2>Course schedule</h2>
  <div class="weekgrid">
    {''.join(cards)}
  </div>
  <p><button type="button" id="reset-progress">Reset my progress</button></p>
</section>


"""
    return page_shell("Home", "index.html", body,
                       description="An unofficial mirror of the ME 2004 Numerical Methods Canvas course "
                                    "shell, organized week by week with links to every lecture video.")

CSS = """
:root{
  --ink:#1c2430; --muted:#5b6672; --line:#e3e7ec; --bg:#fbfbfc; --panel:#ffffff;
  --accent:#8b2f2f; --accent-ink:#6e2424; --focus:#2e5aac;
  --radius:10px;
  font-size:16px;
}
*{box-sizing:border-box;}
html,body{margin:0;padding:0;}
body{
  background:var(--bg); color:var(--ink);
  font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  line-height:1.6;
}
.wrap{max-width:900px;margin:0 auto;padding:0 20px;}
a{color:var(--accent-ink);}
a:hover{color:var(--accent);}

.site-header{border-bottom:1px solid var(--line); background:var(--panel);}
.site-header .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;padding:14px 20px;gap:10px;}
.brand{font-weight:700;font-size:1.15rem;text-decoration:none;color:var(--ink);}
.brand span{font-weight:400;color:var(--muted);font-size:0.85rem;}
nav{display:flex;flex-wrap:wrap;gap:4px 14px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.92rem;}
nav a{text-decoration:none;color:var(--muted);padding:4px 2px;border-bottom:2px solid transparent;}
nav a.active{color:var(--ink);border-bottom-color:var(--accent);font-weight:600;}
nav a:hover{color:var(--ink);}

main{padding:36px 20px 60px;}

.hero h1{font-size:2rem;margin-bottom:0.4em;}
.hero .lede{font-size:1.08rem;color:var(--ink);}

h1{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;letter-spacing:-0.01em;}
h2{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:1.35rem;margin-top:2.2em;border-bottom:1px solid var(--line);padding-bottom:0.3em;}
h3{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}

.howto{padding-left:1.2em;}
.howto li{margin-bottom:0.4em;}

.weekgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;margin-top:1em;}
.weekcard{display:block;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:16px 18px;text-decoration:none;color:var(--ink);transition:border-color .15s, transform .15s;}
.weekcard:hover{border-color:var(--accent);transform:translateY(-1px);}
.weekcard h3{margin:0;font-size:1.1rem;color:var(--accent-ink);}

.weeknav{display:flex;align-items:baseline;justify-content:space-between;gap:12px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;flex-wrap:wrap;}
.weeknav h1{margin:0;font-size:1.6rem;flex:1;text-align:center;}
.weeknav.bottom{margin-top:2.5em;padding-top:1em;border-top:1px solid var(--line);}
.prevnext{text-decoration:none;font-weight:600;white-space:nowrap;}

.blurb{margin-top:1.2em;}
.callout{background:#fbeeea;border:1px solid #e7c6bc;color:var(--accent-ink);border-radius:var(--radius);padding:10px 14px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.95rem;}

.days{margin-top:1.5em;display:flex;flex-direction:column;gap:18px;}
.day{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:16px 20px;}
.day h3{margin:0 0 10px;font-size:1.1rem;color:var(--accent-ink);}
.day .solutions{margin-top:14px;border-top:1px solid #e5e5e5;padding-top:10px;}
.day .solutions summary{cursor:pointer;color:var(--accent-ink);font-weight:600;padding:6px 0;}
.day .note{font-style:italic;color:var(--muted);margin:0.2em 0;}
.day .col{margin-top:10px;}
.day .col h4{margin:0 0 6px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.85rem;text-transform:uppercase;letter-spacing:0.04em;color:var(--muted);}
.day .col h4 .dur{text-transform:none;letter-spacing:normal;font-weight:400;}
.day ul{margin:0;padding-left:0;}
.day .readings ul{list-style:none;padding:0;}
.day .readings li{color:#333;}
.day li{display:flex;align-items:flex-start;gap:8px;}
.day li input{margin:6px 0 0;width:1rem;height:1rem;flex:none;accent-color:var(--accent);cursor:pointer;}
.day li.done a,.day li.done span{opacity:0.55;text-decoration:line-through;}
.progress{margin:6px 0 0;color:var(--muted);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.9rem;}
.videos{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:4px;}
.videos li a{text-decoration:none;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.96rem;}
.videos li a.search{color:var(--focus);}
.videos li a.search::after{content:" (search)";font-size:0.78em;color:var(--muted);}

.site-footer{border-top:1px solid var(--line);margin-top:40px;padding:22px 0;color:var(--muted);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.85rem;}

@media (max-width:600px){
  .day li{gap:12px;padding:9px 0;}
  .day li input{width:1.5rem;height:1.5rem;margin:1px 0 0;}
}
"""

PROGRESS_JS = """(function () {
  var KEY = "me2004-progress";
  var memory = [];
  function load() {
    try { var saved = JSON.parse(localStorage.getItem(KEY)); if (Array.isArray(saved)) return saved; } catch (e) {}
    return memory;
  }
  function save(ids) {
    memory = ids;
    try { localStorage.setItem(KEY, JSON.stringify(ids)); } catch (e) {}
  }
  var boxes = Array.prototype.slice.call(document.querySelectorAll("input[data-id]"));
  function count(el, ids, done) {
    var n = ids.filter(function (id) { return done.indexOf(id) !== -1; }).length;
    el.textContent = n + " of " + ids.length + " completed";
  }
  function render() {
    var done = load();
    boxes.forEach(function (box) {
      box.checked = done.indexOf(box.dataset.id) !== -1;
      box.parentNode.classList.toggle("done", box.checked);
    });
    var page = document.querySelector("[data-page-progress]");
    if (page) count(page, boxes.map(function (b) { return b.dataset.id; }), done);
    document.querySelectorAll("[data-ids]").forEach(function (el) { count(el, JSON.parse(el.dataset.ids), done); });
  }
  boxes.forEach(function (box) {
    box.addEventListener("change", function () {
      var ids = load().filter(function (id) { return id !== box.dataset.id; });
      if (box.checked) ids.push(box.dataset.id);
      save(ids);
      render();
    });
  });
  var reset = document.getElementById("reset-progress");
  if (reset) reset.addEventListener("click", function () {
    if (confirm("Clear all your checkmarks?")) { save([]); render(); }
  });
  window.addEventListener("pageshow", render);
  window.addEventListener("storage", render);
  render();
})();
"""

def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    with open(os.path.join(OUT, "assets", "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    with open(os.path.join(OUT, "assets", "progress.js"), "w", encoding="utf-8") as f:
        f.write(PROGRESS_JS)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_index())
    for w in WEEKS:
        with open(os.path.join(OUT, f"week{w['num']}.html"), "w", encoding="utf-8") as f:
            f.write(render_week(w))
    print("Built", 1 + len(WEEKS), "HTML pages into", OUT)

if __name__ == "__main__":
    main()

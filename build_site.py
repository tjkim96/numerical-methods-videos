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
    # Higher-order ODEs, from the Fall 2022 course
    "Converting 2nd-Order ODEs to 1st-Order Linear System (by Keith Wojciechowski)": "l_YND1hSUmY",
    "Converting 2nd-Order ODEs: Pendulum Example (1/2)": "nPsOjOWotgQ",
    "Converting 2nd-Order ODEs: Pendulum Example (2/2)": "6g2PMZPU_jk",
    "Epidemic (1/2)": "2b0MdaWBJtM",
    "Epidemic (2/2)": "MqRgJBaJKII",
    "Mass-Spring-Damper System (1/2)": "6GgOQdrIRCk",
    "Mass-Spring-Damper System (2/2)": "6BqsahuUvFc",
    "Mass-Spring-Damper System: Design Problem (1/2)": "7v6fwxHKBcc",
    "Mass-Spring-Damper System: Design Problem (2/2)": "N8qKdETa3mw",
}

# Video lengths in seconds, from YouTube
DURATIONS = {
    "xTyHBlfpBPI": 735,
    "2wmRbFlLDec": 560,
    "OwTsm3aCQMY": 431,
    "qx6NQAIx7-Y": 382,
    "mw-zAnGnEsM": 643,
    "P0X3iDqHYRw": 837,
    "1bgfMs_44NE": 909,
    "mWJWb-uBwaU": 519,
    "1RgVqHmqwZo": 387,
    "X4wmyrQUi-8": 457,
    "Q2Qkd1mnGAc": 553,
    "_RPRt4Dxlm8": 267,
    "Z_kzlvlARck": 303,
    "lLunlQi5QA8": 237,
    "2IUnjWjjw1o": 272,
    "nhtbycofPCc": 567,
    "B4xDHuwgyvs": 535,
    "1Nbu6rU4VEQ": 736,
    "YUBkeC8fchw": 236,
    "WHYLlmw4wO8": 634,
    "uLVJNrlBW5Y": 580,
    "dxRRl6Yh8-c": 332,
    "qHTfGIqK04k": 407,
    "KRb4Oetbkq4": 338,
    "9mIsWGLMF4Y": 1721,
    "3m1gJ-L7dHo": 476,
    "qY0aqMuFT3c": 833,
    "pFCVttATL50": 287,
    "pZDU1fHA4OA": 428,
    "OWD5sttUU88": 405,
    "OAiG-dX6dcQ": 358,
    "dzzYXya9s64": 217,
    "PMoi8QR-fDs": 804,
    "G3txcntNZWQ": 485,
    "U5Jx2N0ezG4": 2879,
    "QiqcFKPIwWQ": 197,
    "LXTBGlS3KBM": 431,
    "bHg7_d_D0_8": 2834,
    "b1CFNSR3f40": 1018,
    "03Lg60MTSdM": 648,
    "JJgJZzDawNo": 819,
    "P1NyusxiLEY": 345,
    "lI9g9rwwRtg": 643,
    "MRPWcAlhHAs": 306,
    "9IkSMr9ivPc": 422,
    "THIdS9IW714": 679,
    "nZOg15CLsWk": 980,
    "Ys1DgXpQgd4": 843,
    "HgdSAe8tqNs": 556,
    "A5AvITOu5jE": 483,
    "xN8TOBw2nGg": 717,
    "y0AjJeeWoNM": 656,
    "OvQBZ7JB49c": 639,
    "qlB3zagYYR8": 520,
    "NxTFpE16Fzk": 734,
    "nBqCxq3Kp3g": 3573,
    "7oa-XQ5IK6I": 475,
    "ZG2EIxMLyzY": 484,
    "NE4zAVloQPI": 494,
    "pPDnvHlziQM": 482,
    "m5b-xEbpuiI": 596,
    "zeHw9t_uHh4": 446,
    "LOUYI84mog0": 323,
    "Yrvch1CEEtk": 271,
    "eV_JDYaW9Jo": 323,
    "pY11wvM5i3o": 293,
    "UovsP6ACfJQ": 335,
    "wGakH9DmmZU": 418,
    "Njyro3rv0XE": 523,
    "2Va6bcNQ-6A": 512,
    "qBZoadV3v2o": 367,
    "Zq-jTyxsWqc": 409,
    "Cavm4RduP80": 424,
    "MOineRasURA": 267,
    "nW6tkLhBiIQ": 432,
    "DbZYXtFMV50": 281,
    "e9SRGH-u_2g": 415,
    "2pnTsHo2qSM": 279,
    "aGTYUodsz0g": 846,
    "B5aHPHHZWbE": 1122,
    "SOq6UllvA1c": 2614,
    "CcDY8I9z2us": 1178,
    "-2GGYsdim1A": 349,
    "IMYsqbV4CEg": 275,
    "JHtjmvLTGR4": 578,
    "e5JsPcfEC9s": 739,
    "eeW88rkKBD0": 1958,
    "bneVK6GBBxE": 674,
    "PFDM-bwjq-s": 520,
    "Ta_LFoBSrQ0": 334,
    "OuvMKQGCIBc": 595,
    "q9FxdW0tIDE": 478,
    "FV_fAFvwKwk": 565,
    "C-6f8klg_n8": 634,
    "CgSjAtgx_Lk": 484,
    "obpHjzM4vxs": 283,
    "gA7WfmAiyX0": 2710,
    "dnmNhx7sJ5g": 156,
    "lSVQUod8QOU": 207,
    "UGHyO2brTcw": 247,
    "2kaERUM27NM": 427,
    "HkWPMrqjsBU": 370,
    "IIth5JFIlHs": 632,
    "KVDGSkkPTMs": 296,
    "cmMDewgmtwM": 590,
    "Nn76G7HN3v0": 264,
    "EeeNJ5rEYdE": 830,
    "l_YND1hSUmY": 230,
    "nPsOjOWotgQ": 148,
    "6g2PMZPU_jk": 379,
    "2b0MdaWBJtM": 492,
    "MqRgJBaJKII": 790,
    "6GgOQdrIRCk": 459,
    "6BqsahuUvFc": 891,
    "7v6fwxHKBcc": 640,
    "N8qKdETa3mw": 549,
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

# Each lesson is written once. Both course formats below refer to lessons by name.
# "steps" is shown in order: a tuple is a reading, a plain string is a video title.
# Put each reading just before the video it prepares students for.
LESSONS = {
  "intro": dict(title="Course introduction",
    steps=[
      "Tips for Success",
      "What is ME 2004?",
      ('Crimes Against Matrices (PDF)', 'readings/crimes-against-matrices.pdf'),
      "Matrix Terminology Review",
      zero("Ch 2–3: The Basics, Algorithms I (pp. 9–38)", 9),
      "MATLAB Environment, Script Files, and Publishing"],
  ),
  "basics": dict(title="MATLAB basics",
    steps=[
      zero("Sec 4.2–4.5: Arrays, Indexing, and the Colon Operator (pp. 40–45)", 40),
      zero("Sec 6.1: Indexing in Two Dimensions (pp. 75–76)", 75),
      zero("Sec 10.1–10.4: Array Operations (pp. 109–111)", 109),
      "MATLAB Basics",
      zero("Sec 7.1–7.2: Strings and fprintf (pp. 85–91)", 85),
      "The fprintf() Command",
      zero("Sec 4.11: Plot Formatting (pp. 54–56)", 54),
      "Plotting",
      "Bell Curve",
      "Hookian Springs",
      "RLC Circuit",
      "Manning's Equation"],
  ),
  "flow": dict(title="Flow control",
    steps=[
      zero("Ch 5: Logical Operations (pp. 61–73)", 61),
      "Relational Operators (1/2)",
      "Relational Operators (2/2)",
      zero("Sec 10.5: Logical Indexing (pp. 111–112)", 111),
      "Logical Operators (1/2)",
      "Logical Operators (2/2)",
      "If Statements",
      zero("Sec 4.1 and 4.6–4.10: for Loops (pp. 39–40 and 45–54)", 39),
      ("while loop, MATLAB documentation", "https://www.mathworks.com/help/matlab/ref/while.html"),
      zero("Sec 6.2–6.5: Nested Loops (pp. 76–84)", 76),
      "Repetition Structures (1/3)",
      "Repetition Structures (2/3)",
      "Repetition Structures (3/3)",
      "MATLAB Grader Overview"],
  ),
  "functions": dict(title="Function .m files",
    steps=[
      zero("Ch 8: Functions (pp. 93–99)", 93),
      young(2, "Matlab Programs"),
      "Function .m Files (1/2)",
      "Function .m Files (2/2)"],
  ),
  "anonymous": dict(title="Anonymous functions",
    steps=[
      ("Anonymous functions, MATLAB documentation", "https://www.mathworks.com/help/matlab/matlab_prog/anonymous-functions.html"),
      "Anonymous Functions (1/2)",
      "Anonymous Functions (2/2)"],
  ),
  "software": dict(title="Software development",
    steps=[
      "Software Development Process"],
  ),
  "applications": dict(title="Programming examples",
    steps=[
      "Lateral Acceleration of a Vehicle (1/2)",
      "Lateral Acceleration of a Vehicle (2/2)",
      "Change Maker (1/3)",
      "Change Maker (2/3)",
      "Change Maker (3/3)",
      "Annually Compounded Interest (1/3)",
      "Annually Compounded Interest (2/3)",
      "Annually Compounded Interest (3/3)"],
  ),
  "unit_step": dict(title="Unit step function",
    steps=[
      ('heaviside() MATLAB documentation', 'https://www.mathworks.com/help/symbolic/sym.heaviside.html'),
      ('Heaviside/Unit Step Function, Wikipedia (optional)', 'https://en.wikipedia.org/wiki/Heaviside_step_function'),
      "Unit Step Function (1/2)",
      "Unit Step Function (2/2)",
      "Projectile Velocity (1/2)",
      "Projectile Velocity (2/2)"],
  ),
  "modeling": dict(title="Mathematical modeling and debugging",
    steps=[
      zero("Sec 2.7, 4.13, 5.8, and 8.4: Common Errors (pp. 26, 56, 72, and 98)", 26),
      ('Techniques for Debugging MATLAB M-files, PDF (optional)', 'readings/debugging-matlab-m-files.pdf'),
      "Physical Processes & Mathematical Modeling"],
  ),
  "errors": dict(title="Numerical errors",
    steps=[
      "Numerical Errors (1/2)",
      "Numerical Errors (2/2)"],
  ),
  "linear_intro": dict(title="Linear algebra and solving linear systems",
    steps=[
      "Linear Algebra Intro",
      "Solving Linear Algebra Problems in MATLAB",
      "Existence and Uniqueness of Solutions",
      "Rope Tension (1/2)",
      "Rope Tension (2/2)"],
  ),
  "linear_apps": dict(title="Linear systems examples",
    steps=[
      "Wheatstone Bridge (1/2)",
      "Wheatstone Bridge (2/2)",
      "Column Elongation",
      "Traffic Network (1/2)",
      "Traffic Network (2/2)"],
  ),
  "inverse": dict(title="Matrix inverse and norms",
    steps=[
      "Matrix Inverse",
      "Vector/Matrix Norms",
      "Reactor Concentrations",
      "Truss (1/2)",
      "Truss (2/2)"],
  ),
  "curve_fitting": dict(title="Curve fitting",
    steps=[
      young(20, "Least Squares Fitting", ' (only up to the "Drag coefficients" section)'),
      zero("Sec 11.2: Fitting Data (pp. 113–114)", 113),
      "Curve Fitting (1/2)",
      ('fit() MATLAB documentation', 'https://www.mathworks.com/help/curvefit/fit.html'),
      ('fit() postprocessing (read coeffvalues() and plot() docs)', 'https://www.mathworks.com/help/curvefit/fit-postprocessing.html'),
      "Curve Fitting (2/2)",
      "Charles's Law"],
  ),
  "regression": dict(title="Nonlinear regression and interpolation",
    steps=[
      ('List of library models for curve/surface fitting', 'https://www.mathworks.com/help/curvefit/list-of-library-models-for-curve-and-surface-fitting.html'),
      young(20, "Least Squares Fitting", ' ("Drag coefficients" section and Exercise 20.2)'),
      zero("Sec 11.3: Nonlinear Data (p. 115)", 115),
      "Nonlinear Regression",
      "RC Circuit",
      "Animal Metabolism",
      "Nonlinear Regression Example 3",
      "Polynomial Regression Example",
      ('Linear Interpolation, Westerink, University of Notre Dame (PDF)', 'readings/linear-interpolation-westerink.pdf'),
      ('interp1() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/double.interp1.html'),
      "Linear Interpolation (1/2)",
      "Linear Interpolation (2/2)",
      "Steam Table Interpolation"],
  ),
  "midterm1": dict(title="Midterm Exam 1",
    files=[
          ("📝 Start here", [
            ("Midterm Exam 1 Guidelines (PDF)", "exams/midterm/midterm-guidelines.pdf"),
            ("Study Guide (PDF)", "exams/midterm/midterm-study-guide.pdf")]),
          ("📝 Practice exam (Sampler)", [
            ("Sampler, Parts 1 and 2 (PDF)", "exams/midterm/midterm-sampler.pdf"),
            ("SquarerootDriver_Lastname.m (starter code, Part 2 Problem 1)", "exams/midterm/SquarerootDriver_Lastname.m")]),
          ("📝 Midterm Exam 1", [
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
          ("Midterm Exam 1", [
            ("Part 1 solution (PDF)", "exams/midterm/solutions/midterm-part-1-solution.pdf"),
            ("Part 2 grading rubric (PDF)", "exams/midterm/solutions/midterm-part-2-rubric.pdf"),
            ("Markov_Solution.m (Part 2 Problem 1)", "exams/midterm/solutions/Markov_Solution.m"),
            ("PlaneDriver_Solution.m (Part 2 Problem 2)", "exams/midterm/solutions/PlaneDriver_Solution.m")]),
        ],
  ),
  "bisection": dict(title="Root finding: graphical and bisection methods",
    steps=[
      young(5, "The Bisection Method and Locating Roots"),
      "Root Finding Introduction",
      "Root Finding: Graphical Method",
      "Bisection Method",
      "Manual Iterations of the Bisection Method",
      "MATLAB Implementation of the Bisection Method",
      "Critical Channel Depth"],
  ),
  "newton": dict(title="Newton-Raphson method",
    steps=[
      young(3, "Newton's Method and Loops"),
      "Newton-Raphson Method",
      "Manual Iterations of the Newton-Raphson Method",
      young(4, "Controlling Error and Conditional Statements"),
      "MATLAB Implementation of the Newton-Raphson Method",
      "ODE Fixed Points"],
  ),
  "fzero": dict(title="The fzero() function",
    steps=[
      ('fzero() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/fzero.html'),
      "The fzero() Function",
      "Redlich–Kwong Equation",
      "Population Study"],
  ),
  "moody": dict(title="Moody diagram",
    steps=[
      ('Moody chart, Wikipedia (optional)', 'https://en.wikipedia.org/wiki/Moody_chart'),
      "Moody Diagram (1/2)",
      "Moody Diagram (2/2)"],
  ),
  "differentiation": dict(title="Numerical differentiation",
    steps=[
      young(27, "Numerical Differentiation", ' (skip the "Partial Derivatives" section)'),
      "Numerical Differentiation",
      "Stopping Distances",
      "Vehicle Pitch Rate (1/2)",
      "Vehicle Pitch Rate (2/2)",
      "Numerical Differentiation: Step Size Exploration"],
  ),
  "pulse": dict(title="Unit pulse and delta functions",
    steps=[
      "Integration Review",
      "Step/Delta Integrals",
      "Pulse Function (1/2)",
      "Pulse Function (2/2)"],
  ),
  "trapezoid": dict(title="Trapezoidal rule",
    steps=[
      young(21, "Integration: Left, Right and Trapezoid Rules"),
      "Trapezoidal Rule Review",
      ('trapz() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/trapz.html'),
      ('cumtrapz() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/cumtrapz.html'),
      ('integral() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/integral.html'),
      "Trapezoidal Rule Demo",
      "Shear/Moment Diagrams",
      "Mechanical Work",
      "Space-Time Diagrams"],
  ),
  "ode_intro": dict(title="Introduction to ODEs",
    steps=[
      "ODEs Introduction",
      "1st Order ODEs Overview",
      "Sketching Phase Portraits and Anticipated Solutions (1/3)",
      "Sketching Phase Portraits and Anticipated Solutions (2/3)",
      "Sketching Phase Portraits and Anticipated Solutions (3/3)"],
  ),
  "ode45": dict(title="Solving ODEs with ode45()",
    steps=[
      ('ode45() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/ode45.html'),
      "The ode45() Function",
      ('Summary of ODE options, MATLAB documentation', 'https://www.mathworks.com/help/matlab/math/summary-of-ode-options.html'),
      "Skydiver (1/2)",
      "Skydiver (2/2)",
      "Population Model (1/2)",
      "Population Model (2/2)",
      "Lumped Thermal Mass (1/2)",
      "Lumped Thermal Mass (2/2)"],
  ),
  "state_space": dict(title="Higher-order ODEs as first-order systems",
    steps=[
      young(29, "Reduction of Higher Order Equations to Systems"),
      "Converting 2nd-Order ODEs to 1st-Order Linear System (by Keith Wojciechowski)",
      ('A brief introduction to using ode45 in MATLAB, PDF (optional)', 'readings/intro-to-ode45-berkeley.pdf'),
      "Converting 2nd-Order ODEs: Pendulum Example (1/2)",
      "Converting 2nd-Order ODEs: Pendulum Example (2/2)"],
  ),
  "applying": dict(title="Applying ODEs to engineering problems",
    steps=[
      "Epidemic (1/2)",
      "Epidemic (2/2)",
      "Mass-Spring-Damper System (1/2)",
      "Mass-Spring-Damper System (2/2)",
      "Mass-Spring-Damper System: Design Problem (1/2)",
      "Mass-Spring-Damper System: Design Problem (2/2)"],
  ),
  "midterm2": dict(title="Midterm Exam 2",
    files=[
          ("📝 Start here", [
            ("Midterm Exam 2 Guidelines (PDF)", "exams/midterm2/midterm-2-guidelines.pdf"),
            ("Study Guide (PDF)", "exams/midterm2/midterm-2-study-guide.pdf")]),
          ("📝 Practice exam (Sampler)", [
            ("Sampler, Parts 1 and 2 (PDF)", "exams/midterm2/midterm-2-sampler.pdf"),
            ("DroneData_F23.mat (Part 2 Problem 1; variables are named t_Jaisohn, t_Matt, v_Jaisohn, v_Matt)", "exams/midterm2/DroneData_F23.mat"),
            ("Arlington_Weather.mat (Part 2 Problem 4)", "exams/midterm2/Arlington_Weather.mat"),
            ("Data_FinalF23.mat (Part 2 Problem 5)", "exams/midterm2/Data_FinalF23.mat"),
            ("numericDerivatives.m (helper function)", "exams/midterm2/numericDerivatives.m")]),
          ("📝 Midterm Exam 2", [
            ("Part 1: pencil and paper, 50 minutes (PDF)", "exams/midterm2/midterm-2-part-1.pdf"),
            ("Part 2: MATLAB, 50 minutes (PDF)", "exams/midterm2/midterm-2-part-2.pdf")]),
        ],
    solutions=[
          ("Practice exam (Sampler)", [
            ("Part 1 solution (PDF)", "exams/midterm2/solutions/midterm-2-sampler-part-1-solution.pdf"),
            ("Drone_Solution.m (Part 2 Problem 1)", "exams/midterm2/solutions/Drone_Solution.m"),
            ("Raindrops_Solution.m (Part 2 Problem 2)", "exams/midterm2/solutions/Raindrops_Solution.m"),
            ("RLC_ODE_Solution.m (Part 2 Problem 3)", "exams/midterm2/solutions/RLC_ODE_Solution.m"),
            ("Arlington_Solution.m (Part 2 Problem 4)", "exams/midterm2/solutions/Arlington_Solution.m"),
            ("AirplaneFuel_Solution.m (Part 2 Problem 5)", "exams/midterm2/solutions/AirplaneFuel_Solution.m"),
            ("MichaelisMenten_Solution.m (Part 2 Problem 6)", "exams/midterm2/solutions/MichaelisMenten_Solution.m"),
            ("Sopt_Solution.m (Part 2 Problem 7)", "exams/midterm2/solutions/Sopt_Solution.m"),
            ("DualSpringMass_Solution.m (Part 2 Problem 8)", "exams/midterm2/solutions/DualSpringMass_Solution.m")]),
          ("Midterm Exam 2", [
            ("Part 1 solution (PDF)", "exams/midterm2/solutions/midterm-2-part-1-solution.pdf"),
            ("Part 2 grading rubric (PDF)", "exams/midterm2/solutions/midterm-2-part-2-rubric.pdf"),
            ("NewtonLawCooling_Solution.m (Part 2 Problem 1)", "exams/midterm2/solutions/NewtonLawCooling_Solution.m"),
            ("InterestRate_Solution.m (Part 2 Problem 2)", "exams/midterm2/solutions/InterestRate_Solution.m"),
            ("BrineTanks_Solution.m (Part 2 Problem 3)", "exams/midterm2/solutions/BrineTanks_Solution.m")]),
        ],
  ),
}

# 6-week (summer) format
WEEKS = [
  dict(num=1,
    blurb="""The first week of class is dedicated to reviewing MATLAB fundamentals. We're operating under
    the assumption that everyone has at least some prior MATLAB experience. Wednesday's videos introduce
    the course. Thursday's videos contain examples covering various facets of MATLAB (plotting, working
    with vectors, etc.). Friday's videos cover flow control.""",
    days=[
      dict(date="Wednesday", lessons=['intro']),
      dict(date="Thursday", lessons=['basics']),
      dict(date="Friday", lessons=['flow']),
    ]),
  dict(num=2,
    blurb="""This week's content builds on your MATLAB foundation. Monday's videos introduce anonymous
    functions and function .m-files. Wednesday's videos cover the Unit Step Function, arguably one of the
    most important functions in all of engineering — the first two are given by Dr. Brian Vick, a ME
    professor at VT and the godfather of this course. Thursday's lectures take a step back from coding and
    examine the big picture: why mathematical modeling is important.
    Friday's videos cover numerical errors, used extensively starting in Week 4.""",
    days=[
      dict(date="Monday", lessons=['functions', 'anonymous', 'software']),
      dict(date="Tuesday", lessons=['applications']),
      dict(date="Wednesday", lessons=['unit_step']),
      dict(date="Thursday", lessons=['modeling']),
      dict(date="Friday", lessons=['errors']),
    ]),
  dict(num=3,
    blurb="""This week is dedicated to Linear Algebra — arguably the most important numerical methods
    topic. Monday reviews concepts from a Linear Algebra math course plus introductory examples; Tuesday
    covers more complex examples; Wednesday introduces the Matrix Inverse and Vector/Matrix norms.
    Thursday we switch gears to Curve Fitting, an application of Linear Algebra, and Friday covers
    Nonlinear Regression and 1D Linear Interpolation. Midterm Exam 1 follows on the next Monday and
    covers everything through this Friday's class.""",
    callout="Midterm Exam 1 is the following Monday — it covers everything from the first day of class up to and including this Friday's class.",
    days=[
      dict(date="Monday", lessons=['linear_intro']),
      dict(date="Tuesday", lessons=['linear_apps']),
      dict(date="Wednesday", lessons=['inverse']),
      dict(date="Thursday", lessons=['curve_fitting']),
      dict(date="Friday", lessons=['regression']),
    ]),
  dict(num=4,
    blurb="""Last week we learned about Linear Algebra. This week we learn about Nonlinear Algebra, a.k.a.
    Root Finding — how to solve equations that cannot (or cannot easily) be linearized. Tuesday introduces
    the Graphical and Bisection Methods, Wednesday introduces Newton-Raphson, and Thursday introduces
    MATLAB's built-in solver fzero().""",
    callout="Midterm Exam 1 is Monday! It covers everything through last Friday's class.",
    days=[
      dict(date="Monday", lessons=['midterm1'],
        note="Midterm Exam 1. These files are from Spring 2024, when the course ran at a slower pace: "
             "\"Weeks 1-6\" in them match Week 1 through Wednesday of Week 3 here, so Curve Fitting and "
             "Interpolation are not covered. Ignore the dates, rooms, and Canvas instructions."),
      dict(date="Tuesday", lessons=['bisection']),
      dict(date="Wednesday", lessons=['newton']),
      dict(date="Thursday", lessons=['fzero']),
      dict(date="Friday", lessons=['moody']),
    ]),
  dict(num=5,
    blurb="""We switch gears to Numerical Differentiation and Integration. Monday covers Numerical
    Differentiation; Tuesday reviews the Unit Step Function and covers the Unit Pulse and Delta Function;
    Wednesday covers the Trapezoid Rule (and its variants), concluding the Calculus unit. Friday begins the
    final unit of the course: ODEs, starting with 1st order ODEs and sketching phase portraits.""",
    days=[
      dict(date="Monday", lessons=['differentiation']),
      dict(date="Tuesday", lessons=['pulse']),
      dict(date="Wednesday", lessons=['trapezoid']),
      dict(date="Friday", lessons=['ode_intro']),
    ]),
  dict(num=6,
    blurb="""We finish ODEs. Monday solves them numerically with MATLAB's built-in solver ode45(), Tuesday turns
    higher-order ODEs into first-order systems, and Wednesday applies them to engineering problems. The course
    wraps up with Midterm Exam 2.""",
    days=[
      dict(date="Monday", lessons=['ode45']),
      dict(date="Tuesday", lessons=['state_space']),
      dict(date="Wednesday", lessons=['applying']),
      dict(date="Friday", lessons=['midterm2'],
        note="Midterm Exam 2. These files are from Spring 2024, so their week numbers don't match the ones here. "
             "The exam is cumulative and emphasizes curve fitting through higher-order ODEs. "
             "Ignore the dates, rooms, and Canvas instructions."),
    ]),
]

# 15-week (semester) format, based on Spring 2024
SEMESTER = [
  dict(num=1,
    blurb='Welcome to ME 2004! We start by reviewing MATLAB fundamentals: the environment, script files, input/output, and plotting. We then apply them to practical problems.',
    lessons=['intro', 'basics'],
  ),
  dict(num=2,
    blurb='Flow control, such as if statements and loops, lets us make complex decisions and repeat calculations.',
    lessons=['flow'],
  ),
  dict(num=3,
    blurb='Functions break a large problem into smaller parts and keep code organized. We then put functions and flow control to work in several examples.',
    lessons=['functions', 'software', 'applications'],
  ),
  dict(num=4,
    blurb='The unit step function appears in every branch of engineering. Dr. Brian Vick shows how to implement it in MATLAB. We then step back to the big picture: why mathematical modeling matters, and why MATLAB, a glorified calculator, is not immune to errors.',
    lessons=['unit_step', 'modeling', 'errors'],
  ),
  dict(num=5,
    blurb='Linear algebra is arguably the most important numerical methods topic. MATLAB makes solving a system easy. The hard part is deriving the matrix and vector by hand, so work slowly.',
    lessons=['linear_intro', 'linear_apps'],
  ),
  dict(num=6,
    blurb='These videos are short but abstract, and may not sink in on the first watch. These questions tend to be the most missed on Midterm Exam 1.',
    lessons=['inverse'],
  ),
  dict(num=7,
    blurb='Curve fitting is an application of linear algebra. We cover linear and nonlinear least-squares regression, then 1D linear interpolation, which you will use again in Thermodynamics and Heat Transfer.',
    callout="Midterm Exam 1 is next week. It covers Weeks 1–6, so this week's curve fitting is not on it.",
    lessons=['curve_fitting', 'regression'],
  ),
  dict(num=8,
    blurb='Midterm Exam 1 covers Weeks 1–6. There are no new videos this week.',
    lessons=['midterm1'],
    notes={'midterm1': 'These files are from Spring 2024. "Weeks 1-6" in them match Weeks 1–6 here. Ignore the dates, rooms, and Canvas instructions.'},
  ),
  dict(num=9,
    blurb='Many equations cannot be linearized, or only with great effort. Root finding solves them. We start with anonymous functions, then the graphical and bisection methods.',
    lessons=['anonymous', 'bisection'],
  ),
  dict(num=10,
    blurb="Newton-Raphson and MATLAB's fzero() let you solve large, intimidating equations in seconds. The Moody diagram, a cornerstone of fluid mechanics, puts it together.",
    lessons=['newton', 'fzero', 'moody'],
  ),
  dict(num=11,
    blurb='How do we differentiate and integrate on a computer? We cover numerical differentiation, then revisit the unit step function to build pulse and delta functions.',
    lessons=['differentiation', 'pulse'],
  ),
  dict(num=12,
    blurb='The trapezoidal rule completes the calculus unit. We then begin ODEs, the last unit, by sketching phase portraits and anticipated solutions for first-order equations.',
    lessons=['trapezoid', 'ode_intro'],
  ),
  dict(num=13,
    blurb='We solve first-order ODEs numerically and check the results against our sketches. ode45() only takes first-order equations, so we learn to convert higher-order ODEs into a first-order system.',
    lessons=['ode45', 'state_space'],
  ),
  dict(num=14,
    blurb='Examples of systems of ODEs, ending with a design problem.',
    lessons=['applying'],
  ),
  dict(num=15,
    blurb='Midterm Exam 2. There are no new videos this week.',
    lessons=['midterm2'],
    notes={'midterm2': 'These files are from Spring 2024, so their week numbers can differ by a week from the ones here. The exam is cumulative and emphasizes curve fitting through higher-order ODEs. Ignore the dates, rooms, and Canvas instructions.'},
  ),
]

# Homework files for each week page, keyed by (format, week number). Example:
#   ("6", 1): [("Homework 1 (PDF)", "homework/6-week/hw1.pdf")],
# Put the files under docs/homework/. Weeks not listed show a placeholder.
HOMEWORK = {
}

# The two formats: (label, page-name prefix, weeks)
FORMATS = {
    "6": ("6-week", "week", WEEKS),
    "15": ("15-week", "sem-week", SEMESTER),
}

# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------
def esc(s): return html.escape(s, quote=True)

def nav_links(fmt, active):
    def link(href, label):
        return f'      <a href="{href}" class="{"active" if href == active else ""}">{label}</a>'
    links = [link("index.html", "Home")]
    if fmt:
        _, prefix, weeks = FORMATS[fmt]
        links.append('      <span class="navlabel">Week</span>')
        links += [link(f"{prefix}{w['num']}.html", w["num"]) for w in weeks]
    else:
        links += [link("index.html#weeks-6", "6-week"), link("index.html#weeks-15", "15-week")]
    return "\n".join(links)

def page_shell(title, active, body, description="", fmt=None):
    nav_html = nav_links(fmt, active)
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

def reading_id(reading):
    text = reading if isinstance(reading, str) else reading[0]
    return f"r:{text}"

def week_lessons(w):
    """Lesson names in a week, for either format."""
    return w["lessons"] if "lessons" in w else [n for d in w["days"] for n in d["lessons"]]

def week_ids(w):
    return [reading_id(x) if isinstance(x, tuple) else video_id(x)
            for name in week_lessons(w) for x in LESSONS[name].get("steps", [])]

def runtime(titles):
    s = sum(DURATIONS[KNOWN[t]] for t in titles)
    return f"{s//3600}:{s%3600//60:02d}:{s%60:02d}" if s >= 3600 else f"{s//60}:{s%60:02d}"

def render_reading(reading):
    text, url = reading
    return (f'<li class="reading">{checkbox(reading_id(reading), text)}'
            f'<a href="{esc(url)}" target="_blank" rel="noopener">📖 {esc(text)}</a></li>')

def render_video(t):
    href, direct = video_link(t)
    cls = "" if direct else " class=\"search\""
    title_attr = "" if direct else ' title="Opens a search for this exact lecture title on the channel"'
    return f'<li>{checkbox(video_id(t), t)}<a href="{href}"{cls}{title_attr} target="_blank" rel="noopener">▶ {esc(t)}</a></li>'

def render_steps(steps):
    items = [render_reading(x) if isinstance(x, tuple) else render_video(x) for x in steps]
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

def render_card(heading, lessons, note=None):
    """One card: a day in the 6-week format, or a lesson in the 15-week format."""
    merged = {k: [x for l in lessons for x in l.get(k, [])] for k in ("files", "solutions", "steps")}
    parts = ['<article class="day">', f'<h3>{esc(heading)}</h3>']
    if note:
        parts.append(f'<p class="note">{esc(note)}</p>')
    if merged["files"]:
        parts.append(render_files(merged["files"]))
    if merged["solutions"]:
        parts.append('<details class="solutions"><summary>Show solutions</summary>')
        parts.append(render_files(merged["solutions"]))
        parts.append('</details>')
    if merged["steps"]:
        videos = [x for x in merged["steps"] if isinstance(x, str)]
        mixed = len(videos) < len(merged["steps"])
        title = "📖 Read, then 🎬 watch" if mixed else "🎬 Lectures"
        length = ("videos: " if mixed else "") + runtime(videos)
        parts.append(f'<div class="col"><h4>{title} <span class="dur">({length})</span></h4>')
        parts.append(render_steps(merged["steps"]))
        parts.append('</div>')
    parts.append('</article>')
    return "\n".join(parts)

def render_homework(fmt, num):
    files = HOMEWORK.get((fmt, num))
    body = (render_files([("Downloads", files)]) if files
            else '<p class="note">This week\'s homework has not been posted yet.</p>')
    return f'<article class="day homework">\n<h3>📝 Week {num} Homework</h3>\n{body}\n</article>'

def format_switch(fmt, w):
    """Links to the matching week in the other format."""
    first = week_lessons(w)[0]
    out = []
    for key, (label, prefix, weeks) in FORMATS.items():
        if key == fmt:
            out.append(f'<span class="on">{label}</span>')
        else:
            match = next(x for x in weeks if first in week_lessons(x))
            out.append(f'<a href="{prefix}{match["num"]}.html">{label}</a>')
    return f'<p class="formats">Format: {"".join(out)}</p>'

def render_week(fmt, w):
    label, prefix, weeks = FORMATS[fmt]
    num, total = w["num"], len(weeks)
    prev = f'<a href="{prefix}{num-1}.html" class="prevnext">← Week {num-1}</a>' if num > 1 else '<span></span>'
    nextw = f'<a href="{prefix}{num+1}.html" class="prevnext">Week {num+1} →</a>' if num < total else '<span></span>'
    callout = f'<p class="callout">⚠️ {esc(w["callout"])}</p>' if w.get("callout") else ""
    if "days" in w:
        cards = [render_card(d["date"], [LESSONS[n] for n in d["lessons"]], d.get("note")) for d in w["days"]]
    else:
        cards = [render_card(LESSONS[n]["title"], [LESSONS[n]], w.get("notes", {}).get(n)) for n in w["lessons"]]
    progress = '<p class="progress" data-page-progress></p>' if week_ids(w) else ""
    cards_html = "\n".join(cards + [render_homework(fmt, num)])
    body = f"""
<div class="weeknav">{prev}<h1>Week {num}</h1>{nextw}</div>
{format_switch(fmt, w)}
<p class="blurb">{esc(w['blurb']).strip()}</p>
{callout}
{progress}
<div class="days">
{cards_html}
</div>
<div class="weeknav bottom">{prev}{nextw}</div>
"""
    return page_shell(f"Week {num} ({label})", f"{prefix}{num}.html", body,
                      description=f"Week {num} reading and lecture schedule for ME 2004, {label} format.", fmt=fmt)

def render_index():
    grids = {}
    for key, (label, prefix, weeks) in FORMATS.items():
        cards = []
        for w in weeks:
            ids = week_ids(w)
            status = (f'<p class="progress" data-ids="{esc(json.dumps(ids))}"></p>' if ids
                      else f'<p class="progress">{esc(LESSONS[week_lessons(w)[0]]["title"])}</p>')
            cards.append(f"""
        <a class="weekcard" href="{prefix}{w['num']}.html">
          <h3>Week {w['num']}</h3>
          {status}
        </a>""")
        grids[key] = "".join(cards)
    body = f"""
<section class="hero">
  <h1>Numerical Methods Course</h1>
  <p class="lede">This is a free course in numerical methods with MATLAB, and anyone is welcome to take it.
  It is derived from ME 2004: Engineering Analysis Using Numerical Methods, which I taught at Virginia Tech
  from 2019 to 2024. The course comes in two formats with the same videos and exams: a 6-week schedule based
  on a summer session and a 15-week schedule based on Spring 2024. Current Virginia Tech ME 2004 students may
  use a different schedule, topic sequence, or set of materials, and should follow their instructor's guidance.</p>
  <p>Every lecture links to my YouTube channel,
     <a href="{CHANNEL}" target="_blank" rel="noopener">@jaisohnkim</a>, which hosts the full video library
     of MATLAB and numerical-methods tutorials.</p>
  <p>Interested in Simulink too? Try my
     <a href="https://tjkim96.github.io/intro-to-simulink/index.html">Intro to Simulink course</a>.</p>
</section>

<section>
  <h2>How to Take This (Free) Course</h2>
  <ol class="howto">
    <li>Pick the <a href="#weeks-6">6-week</a> or <a href="#weeks-15">15-week</a> schedule.</li>
    <li>Work down each list in order. Each <strong>reading</strong> (📖) comes just before the
        <strong>lectures</strong> (▶) it prepares you for.</li>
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
  <h2 id="weeks-6">6-week schedule</h2>
  <div class="weekgrid">
    {grids["6"]}
  </div>
  <h2 id="weeks-15">15-week schedule</h2>
  <p>Checkmarks carry over between the two formats.</p>
  <div class="weekgrid">
    {grids["15"]}
  </div>
  <p><button type="button" id="reset-progress">Reset my progress</button></p>
</section>


"""
    return page_shell("Home", "index.html", body,
                       description="A free numerical methods and MATLAB course, derived from Virginia Tech's "
                                    "ME 2004, organized week by week with readings and lecture videos.")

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

.navlabel{color:var(--muted);padding:4px 0;}
nav a{min-width:1.4em;text-align:center;}
.formats{text-align:center;margin:10px 0 0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:0.9rem;color:var(--muted);}
.formats a,.formats span{display:inline-block;margin-left:8px;padding:2px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none;}
.formats .on{background:var(--accent);border-color:var(--accent);color:#fff;}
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
.day li.reading a{color:var(--ink);}
.day.homework .note{margin:0;}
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
    try { var saved = JSON.parse(localStorage.getItem(KEY)); if (Array.isArray(saved)) return saved.map(function (id) { return id.replace(/^r:\\d+:/, "r:"); }); } catch (e) {}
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
    for key, (label, prefix, weeks) in FORMATS.items():
        for w in weeks:
            with open(os.path.join(OUT, f"{prefix}{w['num']}.html"), "w", encoding="utf-8") as f:
                f.write(render_week(key, w))
    print("Built", 1 + len(WEEKS) + len(SEMESTER), "HTML pages into", OUT)

if __name__ == "__main__":
    main()

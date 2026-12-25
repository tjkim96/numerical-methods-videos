# -*- coding: utf-8 -*-
"""
Generates the static ME 2004 (Numerical Methods) course-mirror website
from structured data transcribed from "Canvas Shell Su22.docx".

Run: python build_site.py
Outputs into ./docs (GitHub Pages can serve straight from /docs).
"""
import os, re, html, json, sys, hashlib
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
    objectives=[
      "Set up the MATLAB environment, write a script file, and publish it",
      "Use basic vector and matrix terminology correctly"],
    steps=[
      "Tips for Success",
      "What is ME 2004?",
      ('Crimes Against Matrices (PDF)', 'readings/crimes-against-matrices.pdf'),
      "Matrix Terminology Review",
      zero("Ch 2–3: The Basics, Algorithms I (pp. 9–38)", 9),
      "MATLAB Environment, Script Files, and Publishing"],
  ),
  "basics": dict(title="MATLAB basics",
    objectives=[
      "Create, index, and compute with vectors and matrices, knowing when to use the dot operator",
      "Format output with fprintf() and make clearly labeled plots"],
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
    objectives=[
      "Build logical expressions and use them for decisions and logical indexing",
      "Repeat calculations with for and while loops, and choose the right one for a problem"],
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
    objectives=[
      "Write a function .m file with inputs and outputs, and call it from a driver script"],
    steps=[
      zero("Ch 8: Functions (pp. 93–99)", 93),
      young(2, "Matlab Programs"),
      "Function .m Files (1/2)",
      "Function .m Files (2/2)"],
  ),
  "anonymous": dict(title="Anonymous functions",
    objectives=[
      "Define and use anonymous functions, and know when they are preferable to a function file"],
    steps=[
      ("Anonymous functions, MATLAB documentation", "https://www.mathworks.com/help/matlab/matlab_prog/anonymous-functions.html"),
      "Anonymous Functions (1/2)",
      "Anonymous Functions (2/2)"],
  ),
  "software": dict(title="Software development",
    objectives=[
      "Describe the steps of the software development process and the benefits of modular design"],
    steps=[
      "Software Development Process"],
  ),
  "applications": dict(title="Programming examples",
    objectives=[
      "Combine loops, conditionals, and functions to solve a multi-step problem"],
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
    objectives=[
      "Express a piecewise function with the unit step function and implement it with heaviside()"],
    steps=[
      ('heaviside() MATLAB documentation', 'https://www.mathworks.com/help/symbolic/sym.heaviside.html'),
      ('Heaviside/Unit Step Function, Wikipedia (optional)', 'https://en.wikipedia.org/wiki/Heaviside_step_function'),
      "Unit Step Function (1/2)",
      "Unit Step Function (2/2)",
      "Projectile Velocity (1/2)",
      "Projectile Velocity (2/2)"],
  ),
  "modeling": dict(title="Mathematical modeling and debugging",
    objectives=[
      "Explain how a physical process becomes a mathematical model",
      "Recognize and fix common MATLAB errors"],
    steps=[
      zero("Sec 2.7, 4.13, 5.8, and 8.4: Common Errors (pp. 26, 56, 72, and 98)", 26),
      ('Techniques for Debugging MATLAB M-files, PDF (optional)', 'readings/debugging-matlab-m-files.pdf'),
      "Physical Processes & Mathematical Modeling"],
  ),
  "errors": dict(title="Numerical errors",
    objectives=[
      "Distinguish roundoff error from truncation error"],
    steps=[
      "Numerical Errors (1/2)",
      "Numerical Errors (2/2)"],
  ),
  "linear_intro": dict(title="Linear algebra and solving linear systems",
    objectives=[
      "Write an engineering system as A x = b and identify its forcing, parameters, and response",
      "Determine whether solutions exist and are unique using rank(), and solve with the backslash operator"],
    steps=[
      "Linear Algebra Intro",
      "Solving Linear Algebra Problems in MATLAB",
      "Existence and Uniqueness of Solutions",
      "Rope Tension (1/2)",
      "Rope Tension (2/2)"],
  ),
  "linear_apps": dict(title="Linear systems examples",
    objectives=[
      "Derive the matrix and vector for circuit, structural, and network problems by hand"],
    steps=[
      "Wheatstone Bridge (1/2)",
      "Wheatstone Bridge (2/2)",
      "Column Elongation",
      "Traffic Network (1/2)",
      "Traffic Network (2/2)"],
  ),
  "inverse": dict(title="Matrix inverse and norms",
    objectives=[
      "Use the determinant and inverse to test invertibility and solve a linear system",
      "Use vector and matrix norms, superposition, and proportionality to judge how a response changes with the forcing"],
    steps=[
      "Matrix Inverse",
      "Vector/Matrix Norms",
      "Reactor Concentrations",
      "Truss (1/2)",
      "Truss (2/2)"],
  ),
  "curve_fitting": dict(title="Curve fitting",
    objectives=[
      "Fit a line or curve to data with fit() and evaluate the fit with R²"],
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
    objectives=[
      "Fit nonlinear models to data",
      "Interpolate with interp1() and explain how interpolation differs from curve fitting"],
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
    objectives=[
      "Apply the material covered up to Midterm Exam 1, both by hand and in MATLAB, under time limits"],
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
    objectives=[
      "Recast a problem as finding the root of f(x) = 0 and locate roots graphically",
      "Apply the bisection method by hand and in MATLAB, using absolute or relative tolerances"],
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
    objectives=[
      "Apply the Newton-Raphson method by hand and in MATLAB, and explain when it can fail"],
    steps=[
      young(3, "Newton's Method and Loops"),
      "Newton-Raphson Method",
      "Manual Iterations of the Newton-Raphson Method",
      young(4, "Controlling Error and Conditional Statements"),
      "MATLAB Implementation of the Newton-Raphson Method",
      "ODE Fixed Points"],
  ),
  "fzero": dict(title="The fzero() function",
    objectives=[
      "Solve nonlinear engineering equations with fzero()"],
    steps=[
      ('fzero() MATLAB documentation', 'https://www.mathworks.com/help/matlab/ref/fzero.html'),
      "The fzero() Function",
      "Redlich–Kwong Equation",
      "Population Study"],
  ),
  "moody": dict(title="Moody diagram",
    objectives=[
      "Use root finding to reproduce the friction-factor curves of the Moody diagram"],
    steps=[
      ('Moody chart, Wikipedia (optional)', 'https://en.wikipedia.org/wiki/Moody_chart'),
      "Moody Diagram (1/2)",
      "Moody Diagram (2/2)"],
  ),
  "differentiation": dict(title="Numerical differentiation",
    objectives=[
      "Estimate derivatives with forward, backward, and central differences",
      "Explain how step size affects the error of a finite difference"],
    steps=[
      young(27, "Numerical Differentiation", ' (skip the "Partial Derivatives" section)'),
      "Numerical Differentiation",
      "Stopping Distances",
      "Vehicle Pitch Rate (1/2)",
      "Vehicle Pitch Rate (2/2)",
      "Numerical Differentiation: Step Size Exploration"],
  ),
  "pulse": dict(title="Unit pulse and delta functions",
    objectives=[
      "Build unit pulse and delta functions from the unit step function and integrate them"],
    steps=[
      "Integration Review",
      "Step/Delta Integrals",
      "Pulse Function (1/2)",
      "Pulse Function (2/2)"],
  ),
  "trapezoid": dict(title="Trapezoidal rule",
    objectives=[
      "Integrate functions and data with the trapezoidal rule, trapz(), and cumtrapz()"],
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
    objectives=[
      "Classify fixed points of a first-order ODE with a phase portrait and sketch the expected solutions"],
    steps=[
      "ODEs Introduction",
      "1st Order ODEs Overview",
      "Sketching Phase Portraits and Anticipated Solutions (1/3)",
      "Sketching Phase Portraits and Anticipated Solutions (2/3)",
      "Sketching Phase Portraits and Anticipated Solutions (3/3)"],
  ),
  "ode45": dict(title="Solving ODEs with ode45()",
    objectives=[
      "Solve first-order ODEs with ode45() and control its accuracy with odeset()"],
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
    objectives=[
      "Convert a higher-order ODE into a system of first-order ODEs"],
    steps=[
      young(29, "Reduction of Higher Order Equations to Systems"),
      "Converting 2nd-Order ODEs to 1st-Order Linear System (by Keith Wojciechowski)",
      ('A brief introduction to using ode45 in MATLAB, PDF (optional)', 'readings/intro-to-ode45-berkeley.pdf'),
      "Converting 2nd-Order ODEs: Pendulum Example (1/2)",
      "Converting 2nd-Order ODEs: Pendulum Example (2/2)"],
  ),
  "applying": dict(title="Applying ODEs to engineering problems",
    objectives=[
      "Model, solve, and interpret engineering systems of ODEs, including for a design decision"],
    steps=[
      "Epidemic (1/2)",
      "Epidemic (2/2)",
      "Mass-Spring-Damper System (1/2)",
      "Mass-Spring-Damper System (2/2)",
      "Mass-Spring-Damper System: Design Problem (1/2)",
      "Mass-Spring-Damper System: Design Problem (2/2)"],
  ),
  "midterm2": dict(title="Midterm Exam 2",
    objectives=[
      "Apply the whole course, with emphasis on curve fitting through higher-order ODEs, by hand and in MATLAB"],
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
    blurb="Welcome to the course, which begins by building the MATLAB foundation that everything else rests on. This week you set up the environment, work with vectors and plots, and control the flow of a program with logic and loops. Next week you will package those skills into functions and start applying them to engineering models, so the habits you build now will be used in every week that follows.",
    lessons=["intro", "basics", "flow"],
    daynames=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]),
  dict(num=2,
    blurb="Last week covered the basics of MATLAB: arrays, plotting, logic, and loops. This week you organize that code into functions, meet the unit step function, and step back to ask how physical systems become mathematical models and where numerical errors come from. Next week turns to linear systems and data fitting, the first large class of models that MATLAB can solve for you.",
    days=[
      dict(date="Monday", lessons=['functions', 'anonymous', 'software']),
      dict(date="Tuesday", lessons=['applications']),
      dict(date="Wednesday", lessons=['unit_step']),
      dict(date="Thursday", lessons=['modeling']),
      dict(date="Friday", lessons=['errors']),
    ]),
  dict(num=3,
    blurb="With programming, modeling, and error concepts in place, you are ready for your first major numerical method. This week you solve systems of linear equations, examine the matrix inverse and norms, and then use linear algebra to fit curves to data and interpolate between points. Next week you take Midterm Exam 1 and move from linear equations to nonlinear ones, which cannot be solved in a single step.",
    callout="Midterm Exam 1 is the following Monday — it covers everything from the first day of class up to and including this Friday's class.",
    days=[
      dict(date="Monday", lessons=['linear_intro']),
      dict(date="Tuesday", lessons=['linear_apps']),
      dict(date="Wednesday", lessons=['inverse']),
      dict(date="Thursday", lessons=['curve_fitting']),
      dict(date="Friday", lessons=['regression']),
    ]),
  dict(num=4,
    blurb="Last week's linear systems could be solved directly, but many engineering equations are nonlinear. After Midterm Exam 1, this week introduces root finding: the graphical, bisection, and Newton-Raphson methods, and MATLAB's fzero() function. These methods show how a computer closes in on an answer through repeated estimates, and next week applies that idea of numerical approximation to calculus.",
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
    blurb="Root finding showed that a computer can reach accurate answers through careful approximation. This week applies the same thinking to calculus, estimating derivatives with finite differences and integrals with the trapezoidal rule, and then begins ordinary differential equations (ODEs) with phase portraits. Next week you solve those ODEs numerically, which builds directly on both the derivative and integral ideas here.",
    days=[
      dict(date="Monday", lessons=['differentiation']),
      dict(date="Tuesday", lessons=['pulse']),
      dict(date="Wednesday", lessons=['trapezoid']),
      dict(date="Friday", lessons=['ode_intro']),
    ]),
  dict(num=6,
    blurb="Last week you differentiated and integrated numerically and learned to predict how a first-order ODE behaves. This final week solves ODEs with ode45(), rewrites higher-order equations as first-order systems, and applies them to engineering problems. These problems draw together programming, linear algebra, and numerical approximation, and the course closes with Midterm Exam 2.",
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
    blurb="Welcome to the course, which begins by building the MATLAB foundation that everything else rests on. This week you set up the environment and practice vectors, formatted output, and plotting on practical problems. Next week adds logic and loops, which turn these single calculations into programs that can make decisions.",
    lessons=['intro', 'basics'],
  ),
  dict(num=2,
    blurb="Last week you learned to compute and plot with vectors in MATLAB. This week introduces flow control, so that your code can make decisions with if statements and repeat work with loops. Next week you will package this logic into reusable functions and put it to work on larger problems.",
    lessons=['flow'],
  ),
  dict(num=3,
    blurb="With vectors, logic, and loops in hand, your programs are getting long enough to need structure. This week uses functions and a deliberate software development process to break a large problem into manageable parts, then practices on several examples. Next week turns from how to write code to what it represents: mathematical models of physical systems.",
    lessons=['functions', 'software', 'applications'],
  ),
  dict(num=4,
    blurb="Last week you learned to organize code into functions. This week covers the unit step function for describing abrupt inputs, the path from a physical process to a mathematical model, and the numerical errors that limit any computed answer. Next week you meet one of the most common kinds of model, a system of linear equations.",
    lessons=['unit_step', 'modeling', 'errors'],
  ),
  dict(num=5,
    blurb="Last week showed how physical systems become mathematical models. This week focuses on models that are linear: you will write them in matrix form, check whether a solution exists and is unique, and solve circuit, structural, and network problems. Next week looks deeper at the matrix itself, asking when it can be inverted and how sensitive the answer is.",
    lessons=['linear_intro', 'linear_apps'],
  ),
  dict(num=6,
    blurb="Last week you solved linear systems with MATLAB. This week uses the matrix inverse, determinant, and norms to understand why a system can or cannot be solved and how its response changes with the forcing. Next week applies these linear algebra ideas to fitting curves through experimental data.",
    lessons=['inverse'],
  ),
  dict(num=7,
    blurb="Linear algebra so far has solved systems that have exactly as many equations as they need. This week handles the common case of having more data than unknowns, using least-squares regression, and uses interpolation to estimate values between data points. Next week is Midterm Exam 1, after which the course moves on to nonlinear equations.",
    callout="Midterm Exam 1 is next week. It covers Weeks 1–6, so this week's curve fitting is not on it.",
    lessons=['curve_fitting', 'regression'],
  ),
  dict(num=8,
    blurb="This week pauses new material so that you can consolidate the first half of the course. Midterm Exam 1 covers MATLAB programming, modeling, errors, and linear systems from Weeks 1–6. Next week builds on the same programming skills to solve nonlinear equations, where no single matrix operation gives the answer.",
    lessons=['midterm1'],
    notes={'midterm1': 'These files are from Spring 2024. "Weeks 1-6" in them match Weeks 1–6 here. Ignore the dates, rooms, and Canvas instructions.'},
  ),
  dict(num=9,
    blurb="The first half of the course ended with linear problems that could be solved directly. Many engineering equations are nonlinear, so this week introduces anonymous functions as a compact way to describe them, then finds their roots graphically and by bisection. Next week improves on bisection with faster methods.",
    lessons=['anonymous', 'bisection'],
  ),
  dict(num=10,
    blurb="Last week's bisection method is reliable but slow. This week introduces the Newton-Raphson method and MATLAB's fzero() function, then applies them to real engineering equations, including the Moody diagram. Next week carries the idea of successive numerical approximation into calculus.",
    lessons=['newton', 'fzero', 'moody'],
  ),
  dict(num=11,
    blurb="Root finding showed that a computer can reach accurate answers through careful approximation. This week applies that thinking to derivatives, using finite differences, and revisits the unit step function to build pulses and delta functions that prepare you for integration. Next week completes numerical calculus with the trapezoidal rule and opens the topic of differential equations.",
    lessons=['differentiation', 'pulse'],
  ),
  dict(num=12,
    blurb="Last week you differentiated numerically and integrated step and delta functions. This week uses the trapezoidal rule to integrate measured data, then introduces ordinary differential equations (ODEs) by sketching how their solutions should behave. Next week you compute those solutions numerically and check them against your sketches.",
    lessons=['trapezoid', 'ode_intro'],
  ),
  dict(num=13,
    blurb="Last week you predicted the behavior of first-order ODEs from their phase portraits. This week solves them with ode45() and rewrites higher-order equations as first-order systems, which is the form that solver requires. Next week applies these tools to larger engineering problems.",
    lessons=['ode45', 'state_space'],
  ),
  dict(num=14,
    blurb="Last week gave you the tools to solve ODEs of any order. This week applies them to epidemic and mass-spring-damper systems, ending with a design problem in which the solution guides an engineering decision. These problems bring together programming, linear algebra, and numerical approximation in preparation for Midterm Exam 2.",
    lessons=['applying'],
  ),
  dict(num=15,
    blurb="This final week brings the course together. Midterm Exam 2 is cumulative, with emphasis on curve fitting, root finding, numerical calculus, and ODEs. Each of these builds on the programming and linear algebra of the first half, and together they form a toolkit you can carry into later engineering courses.",
    lessons=['midterm2'],
    notes={'midterm2': 'These files are from Spring 2024, so their week numbers can differ by a week from the ones here. The exam is cumulative and emphasizes curve fitting through higher-order ODEs. Ignore the dates, rooms, and Canvas instructions.'},
  ),
]

# Homework for each week page, keyed by (format, week number).
# Weeks without an entry (the exam weeks) say there is no homework.
HOMEWORK = {
}

# The assignments made by homework_src/build_homework.py are listed automatically.
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "homework_src"))
from problems import SETS, SUMMER, PROBLEMS

def _homework(pdf, weeks):
    keys = [k for w in weeks for k in SETS[w][1]]
    files = [("Assignment", [("Assignment sheet (PDF)", f"homework/{pdf}")])]
    starters = [(f, f"homework/{f}") for k in keys for f in PROBLEMS[k]["files"]]
    solutions = [(f, f"homework/solutions/{f}") for k in keys for f in PROBLEMS[k]["solutions"]]
    if starters:
        files.append(("Starter templates and data", starters))
    return dict(files=files, solutions=[("Homework solutions", solutions)])

HOMEWORK.update({("15", w): _homework(f"15-week-hw{w}.pdf", [w]) for w in SETS})
HOMEWORK.update({("6", n): _homework(f"6-week-hw{n}.pdf", weeks) for n, weeks in SUMMER.items()})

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

def version(text):
    """Changes whenever the file does, so browsers never pair new pages with an old cached copy."""
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


def page_shell(title, active, body, description="", fmt=None):
    nav_html = nav_links(fmt, active)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)} · Numerical Methods</title>
<meta name="description" content="{esc(description)}">
<link rel="stylesheet" href="assets/style.css?v={version(CSS)}">
<link rel="icon" href="data:,">
<script src="assets/progress.js?v={version(PROGRESS_JS)}" defer></script>
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">Numerical&nbsp;Methods</a>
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
            attrs = 'target="_blank" rel="noopener"' if url.endswith(".pdf") else "download"
            parts.append(f'<li><a href="{esc(url)}" {attrs}>{esc(text)}</a></li>')
        parts.append('</ul></div>')
    return "\n".join(parts)

def render_card(heading, lessons, note=None, topic=None):
    """One card: a day in the 6-week format, or a lesson in the 15-week format."""
    merged = {k: [x for l in lessons for x in l.get(k, [])] for k in ("files", "solutions", "steps")}
    subtitle = f' <span class="topic">· {esc(topic)}</span>' if topic else ""
    parts = ['<article class="day">', f'<h3>{esc(heading)}{subtitle}</h3>']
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
    hw = HOMEWORK.get((fmt, num))
    if hw:
        body = (render_files(hw["files"]) + '\n<details class="solutions"><summary>Show solutions</summary>\n'
                + render_files(hw["solutions"]) + '\n</details>')
    else:
        body = '<p class="note">No homework this week. Use the time to prepare for the exam.</p>'
    return f'<article class="day homework">\n<h3>📝 Week {num} Homework</h3>\n{body}\n</article>'

def split_days(names, count):
    """Split the lessons' steps into `count` days with similar workloads.
    A day ends after a video, so each reading stays with the video it precedes,
    and multi-part videos such as (1/2) and (2/2) stay together."""
    blocks, pending = [], []   # each block: (lesson name, steps, seconds)
    for name in names:
        for x in LESSONS[name].get("steps", []):
            pending.append(x)
            if isinstance(x, tuple):
                continue
            part = re.search(r"\((\d+)/(\d+)\)", x)
            if part and part.group(1) != part.group(2):
                continue
            seconds = sum(DURATIONS[KNOWN[v]] if isinstance(v, str) else 300 for v in pending)
            blocks.append((name, pending, seconds))
            pending = []
    n = len(blocks)
    count = min(count, n)
    best = {(0, 0): (0, [])}   # (blocks used, days used) -> (cost, cut points)
    for d in range(1, count + 1):
        for j in range(d, n + 1):
            options = []
            for i in range(d - 1, j):
                if (i, d - 1) not in best:
                    continue
                cost, cuts = best[(i, d - 1)]
                cost += sum(b[2] for b in blocks[i:j]) ** 2
                if i and blocks[i - 1][0] == blocks[i][0]:
                    cost += 600 ** 2   # prefer to break between lessons
                options.append((cost, cuts + [j]))
            best[(j, d)] = min(options)
    start, days = 0, []
    for end in best[(n, count)][1]:
        days.append(blocks[start:end])
        start = end
    return days

def day_cards(w, daynames):
    """Cards for a week listed by lesson, spread over the named days."""
    names, notes = w["lessons"], w.get("notes", {})
    exam = LESSONS[names[0]] if len(names) == 1 and "files" in LESSONS[names[0]] else None
    if exam:   # exam week: prepare, practice, then the exam
        files, sols = exam["files"], exam["solutions"]
        parts = [("Study guide", [files[0]], []), ("Practice exam", [files[1]], [sols[0]]),
                 (exam["title"], [files[2]], [sols[1]])]
        return [render_card(day, [{"files": f, "solutions": so}], notes.get(names[0]) if i == 0 else None, topic)
                for i, (day, (topic, f, so)) in enumerate(zip(daynames, parts))]
    cards, seen = [], set()
    for day, blocks in zip(daynames, split_days(names, len(daynames))):
        here = list(dict.fromkeys(b[0] for b in blocks))
        topic = "; ".join(LESSONS[n]["title"] + (" (continued)" if n in seen else "") for n in here)
        seen.update(here)
        steps = [x for b in blocks for x in b[1]]
        cards.append(render_card(day, [{"steps": steps}], None, topic))
    return cards

def render_objectives(w):
    items = [o for name in week_lessons(w) for o in LESSONS[name]["objectives"]]
    lis = "\n".join(f"<li>{esc(o)}</li>" for o in items)
    return ('<section class="objectives">\n<h2>🎯 Learning Objectives</h2>\n'
            f'<p>By the end of this week, you should be able to:</p>\n<ul>\n{lis}\n</ul>\n</section>')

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
        cards = [render_card(d["date"], [LESSONS[n] for n in d["lessons"]], d.get("note"),
                             "; ".join(LESSONS[n]["title"] for n in d["lessons"])) for d in w["days"]]
    else:
        cards = day_cards(w, w.get("daynames", ["Monday", "Wednesday", "Friday"]))
    progress = '<p class="progress" data-page-progress></p>' if week_ids(w) else ""
    cards_html = "\n".join(cards + [render_homework(fmt, num)])
    body = f"""
<div class="weeknav">{prev}<h1>Week {num}</h1>{nextw}</div>
{format_switch(fmt, w)}
<p class="blurb">{esc(w['blurb']).strip()}</p>
{callout}
{render_objectives(w)}
{progress}
<div class="days">
{cards_html}
</div>
<div class="weeknav bottom">{prev}{nextw}</div>
"""
    return page_shell(f"Week {num} ({label})", f"{prefix}{num}.html", body,
                      description=f"Week {num} reading and lecture schedule for Numerical Methods, {label} format.", fmt=fmt)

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
  <figure class="shot">
    <a href="https://www.youtube.com/watch?v=NxTFpE16Fzk" target="_blank" rel="noopener">
      <img src="https://i.ytimg.com/vi/NxTFpE16Fzk/maxresdefault.jpg" width="1280" height="690"
           alt="A three-member truss diagram and its moment equations beside a MATLAB plot of the member and reaction forces"></a>
    <figcaption>From the lecture Truss (2/2): solving for the forces in a truss with linear algebra in MATLAB.</figcaption>
  </figure>
  <p>Every lecture links to my YouTube channel,
     <a href="{CHANNEL}" target="_blank" rel="noopener">@jaisohnkim</a>, which hosts the full video library
     of MATLAB and numerical-methods tutorials.</p>
  <p>Interested in Simulink too? Try my
     <a href="https://tjkim96.github.io/intro-to-simulink/index.html">Intro to Simulink course</a>.</p>
</section>

<section>
  <h2>Audience</h2>
  <p>This course is intended for first- and second-year (freshman and sophomore) engineering students who have
  taken at least one semester of introductory MATLAB and linear algebra. Differential equations is a
  co-requisite, so you can take it alongside this course.</p>
</section>

<section>
  <h2>How to Take This (Free) Course</h2>
  <ol class="howto">
    <li>Pick the <a href="#weeks-6">6-week</a> or <a href="#weeks-15">15-week</a> schedule.</li>
    <li>Work down each list in order. Each <strong>reading</strong> (📖) comes just before the
        <strong>lectures</strong> (▶) it prepares you for.</li>
    <li>After the readings and lectures, do that week's <strong>Homework</strong>, found at the bottom of
        each week's page.</li>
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
                                    "Numerical Methods, organized week by week with readings and lecture videos.")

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
.shot{margin:1.4em 0;}
.shot img{display:block;width:100%;height:auto;aspect-ratio:1280/690;object-fit:cover;object-position:top;
  border:1px solid rgba(0,0,0,0.15);border-radius:8px;}
.shot figcaption{font-size:0.9rem;opacity:0.75;margin-top:0.4em;}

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
.day h3 .topic{font-weight:400;color:var(--muted);font-size:0.95rem;}
.objectives{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:12px 20px;margin-top:1.2em;}
.objectives h2{margin:0;border:0;padding:0;font-size:1.1rem;color:var(--accent-ink);}
.objectives p{margin:6px 0;}
.objectives ul{margin:0;padding-left:1.2em;}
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

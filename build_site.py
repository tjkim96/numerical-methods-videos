# -*- coding: utf-8 -*-
"""
Generates the static ME 2004 (Numerical Methods) course-mirror website
from structured data transcribed from "Canvas Shell Su22.docx".

Run: python build_site.py
Outputs into ./docs (GitHub Pages can serve straight from /docs).
"""
import math
import os, re, html, json, sys, hashlib
from urllib.parse import quote

OUT = os.path.join(os.path.dirname(__file__), "docs")
CHANNEL = "https://www.youtube.com/@jaisohnkim"
# Form ID from the Formspree dashboard (the part after /f/ in the form's URL).
# Formspree emails each message to the account owner, so no address appears on the site.
# While this is blank, the feedback form is left off the site.
FEEDBACK_FORM_ID = "xrpkrnwr"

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
          ("Start here", [
            ("Midterm Exam 1 Guidelines (PDF)", "exams/midterm/midterm-guidelines.pdf"),
            ("Study Guide (PDF)", "exams/midterm/midterm-study-guide.pdf")]),
          ("Practice exam (Sampler)", [
            ("Sampler, Parts 1 and 2 (PDF)", "exams/midterm/midterm-sampler.pdf"),
            ("SquarerootDriver_Lastname.m (starter code, Part 2 Problem 1)", "exams/midterm/SquarerootDriver_Lastname.m")]),
          ("Midterm Exam 1", [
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
          ("Start here", [
            ("Midterm Exam 2 Guidelines (PDF)", "exams/midterm2/midterm-2-guidelines.pdf"),
            ("Study Guide (PDF)", "exams/midterm2/midterm-2-study-guide.pdf")]),
          ("Practice exam (Sampler)", [
            ("Sampler, Parts 1 and 2 (PDF)", "exams/midterm2/midterm-2-sampler.pdf"),
            ("DroneData_F23.mat (Part 2 Problem 1; variables are named t_Jaisohn, t_Matt, v_Jaisohn, v_Matt)", "exams/midterm2/DroneData_F23.mat"),
            ("Arlington_Weather.mat (Part 2 Problem 4)", "exams/midterm2/Arlington_Weather.mat"),
            ("Data_FinalF23.mat (Part 2 Problem 5)", "exams/midterm2/Data_FinalF23.mat"),
            ("numericDerivatives.m (helper function)", "exams/midterm2/numericDerivatives.m")]),
          ("Midterm Exam 2", [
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
# Short week names for the sidebar, cards, and page headings, with the drawing each one uses
WEEK_NAMES = {
    "6": [("MATLAB basics", "matrix"), ("Functions and modeling", "function"),
          ("Linear systems and curve fitting", "fit"), ("Root finding", "newton"),
          ("Differentiation and integration", "trapezoid"), ("Differential equations", "ode")],
    "15": [("MATLAB basics", "matrix"), ("Flow control", "flow"), ("Functions", "function"),
           ("Modeling and numerical errors", "step"), ("Linear systems", "lines"),
           ("Matrix inverse and norms", "norms"), ("Curve fitting", "fit"), ("Midterm Exam 1", "exam"),
           ("Root finding", "bisection"), ("Newton-Raphson method", "newton"),
           ("Numerical differentiation", "tangent"), ("Numerical integration", "trapezoid"),
           ("Solving ODEs", "ode"), ("Engineering ODEs", "phase"), ("Midterm Exam 2", "exam")],
}

FORMATS = {
    "6": ("6-week", "week", WEEKS),
    "15": ("15-week", "sem-week", SEMESTER),
}

# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------
def esc(s): return html.escape(s, quote=True)

# ---------------------------------------------------------------------------
# Drawings (maroon and orange line art; the graph-paper grid behind them is CSS)
# ---------------------------------------------------------------------------
def polyline(points, cls="m"):
    return f'<polyline class="{cls}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}"/>'

def dot(x, y, r=6):
    return f'<circle class="dot" cx="{x:.0f}" cy="{y:.0f}" r="{r}"/>'

def art_shapes(kind):
    axes = '<path class="axis" d="M30 140H292M30 140V18"/>'
    curve = lambda f, a=30, b=290, step=5: [(x, f(x)) for x in range(a, b + 1, step)]
    if kind == "matrix":
        return "".join(f'<rect class="{"of" if i % 4 == i // 4 else "mf"}" x="{69 + i % 4 * 47}" y="{20 + i // 4 * 42}" width="41" height="36" rx="3"/>'
                       for i in range(12))
    if kind == "flow":   # start, decision, and a loop back
        return ('<rect class="mf" x="24" y="62" width="62" height="36" rx="18"/><path class="m" d="M86 80H122M206 80H238"/>'
                '<path class="of" d="M164 42L206 80L164 118L122 80Z"/><rect class="mf" x="238" y="62" width="58" height="36" rx="3"/>'
                '<path class="m" d="M267 62V24H104V74"/><path class="mf" d="M104 82L97 68H111Z"/>')
    if kind == "function":
        return ('<rect class="mf" x="110" y="38" width="100" height="84" rx="6"/><text class="fx" x="160" y="90">f(x)</text>'
                '<path class="o" d="M28 60H98M28 100H98M210 80H282"/><path class="of" d="M110 60L96 52V68ZM110 100L96 92V108ZM296 80L280 71V89Z"/>')
    if kind == "step":
        return axes + polyline([(30, 112), (150, 112), (150, 45), (288, 45)], "o")
    if kind == "lines":
        return axes + polyline([(42, 126), (284, 32)]) + polyline([(42, 34), (284, 118)], "o") + dot(167, 77, 8)
    if kind == "norms":   # unit circles of the 1-, 2-, and infinity-norms
        return ('<path class="axis" d="M60 80H260M160 12V148"/><rect class="m" x="102" y="22" width="116" height="116"/>'
                '<circle class="o" cx="160" cy="80" r="58"/><path class="m" d="M160 22L218 80L160 138L102 80Z"/>')
    if kind == "fit":
        return axes + polyline([(40, 130), (284, 35)]) + "".join(dot(x, 130 - (x - 40) * .39 + e) for x, e in
            [(55, -9), (95, 10), (130, -12), (170, 8), (205, -6), (245, 11), (272, -8)])
    if kind == "exam":
        return ('<rect class="paper" x="108" y="14" width="104" height="134" rx="4"/>'
                + "".join(f'<path class="m" d="M148 {y}H196"/><path class="o" d="M122 {y}L128 {y + 6}L138 {y - 7}"/>' for y in (44, 80, 116)))
    if kind == "bisection":
        f = lambda x: 122 - ((x - 30) / 258) ** 2 * 92
        return ('<path class="axis" d="M30 85H292M30 140V18"/>' + polyline(curve(f, 30, 288, 6))
                + "".join(f'<path class="o" d="M{a} {y}H{b}M{a} {y - 6}V{y + 6}M{b} {y - 6}V{y + 6}"/>'
                          for a, b, y in [(80, 280, 104), (180, 280, 120), (180, 230, 136)]) + dot(193, 85))
    if kind == "newton":
        f = lambda x: 118 - .055 * ((x - 30) / 60) ** 3 * 24
        out, x = '<path class="axis" d="M30 110H292M30 140V18"/>' + polyline(curve(f, 30, 290)), 282
        for _ in range(2):
            y = f(x); slope = -3 * .055 * 24 / 60 * ((x - 30) / 60) ** 2
            new = x + (110 - y) / slope
            out += f'<path class="o" d="M{x:.0f} {y:.0f}L{new:.0f} 110"/><path class="dash" d="M{new:.0f} 110V{f(new):.0f}"/>' + dot(x, y)
            x = new
        return out + dot(x, f(x))
    if kind == "tangent":
        f = lambda x: 128 - 88 * math.sin((x - 30) / 260 * 2.6)
        slope = -88 * 2.6 / 260 * math.cos(80 / 260 * 2.6)
        return axes + polyline(curve(f)) + polyline([(48, f(110) - 62 * slope), (182, f(110) + 72 * slope)], "o") + dot(110, f(110), 7)
    if kind == "trapezoid":
        q = [(48 + i * 38, 95 - 48 * math.sin(i * .55)) for i in range(7)]
        return axes + "".join(f'<path class="slab" d="M{a:.0f} 140V{b:.0f}L{c:.0f} {d:.0f}V140Z"/>'
                              for (a, b), (c, d) in zip(q, q[1:])) + polyline(q)
    if kind == "ode":
        return axes + polyline(curve(lambda x: 84 - 58 * math.exp(-(x - 30) / 110) * math.cos((x - 30) / 17), step=3), "o")
    if kind == "phase":
        spiral = lambda r, d, t0: [(160 + r * math.exp(-d * t / 10) * math.cos(t / 10 + t0) * 1.75,
                                    80 - r * math.exp(-d * t / 10) * math.sin(t / 10 + t0)) for t in range(0, 220)]
        return ('<path class="axis" d="M30 80H292M160 10V150"/>' + polyline(spiral(66, .13, 0), "o") + polyline(spiral(66, .13, math.pi)))
    raise KeyError(kind)

def art(kind):
    return f'<svg class="art" viewBox="0 0 320 160" aria-hidden="true">{art_shapes(kind)}</svg>'

# ---------------------------------------------------------------------------
# Page frame
# ---------------------------------------------------------------------------
def sidebar(active):
    """Contents list with one collapsible group per format. Both start open; the reader's choice is remembered."""
    def link(href, label):
        return f'<a href="{href}"' + (' class="active" aria-current="page"' if href == active else "") + f'>{label}</a>'
    groups = []
    for key, (label, prefix, weeks) in FORMATS.items():
        items = "\n".join(f'<li>{link(f"{prefix}{w["num"]}.html", f"<b>{w["num"]}</b> {esc(WEEK_NAMES[key][w["num"] - 1][0])}")}</li>' for w in weeks)
        groups.append(f'<details open data-group="{key}"><summary>{label} schedule</summary>\n<ol>\n{items}\n</ol></details>')
    return ('<nav class="sidebar" id="sidebar" aria-label="Course contents">\n' + link("index.html", "Course overview") + "\n"
            + "\n".join(groups) + "\n</nav>\n" + RESTORE_GROUPS)

# Runs right after the sidebar, so groups the reader closed never flash open
RESTORE_GROUPS = """<script>try{JSON.parse(localStorage.getItem("nm-groups")||"[]").forEach(function(k){document.querySelector('[data-group="'+k+'"]').open=false})}catch(e){}</script>"""

TOP_LINKS = f"""<button type="button" id="links-toggle" popovertarget="top-links">Links</button>
  <nav class="top-links" id="top-links" popover aria-label="More from Jaisohn Kim">
    <a href="index.html#feedback">Send Feedback</a>
    <a href="https://tjkim96.github.io/">Jaisohn Kim</a>
    <a href="https://tjkim96.github.io/intro-to-simulink/index.html">Intro to Simulink</a>
    <a href="{CHANNEL}/videos" target="_blank" rel="noopener">YouTube Channel</a>
    <a href="https://github.com/tjkim96" target="_blank" rel="noopener">GitHub</a>
  </nav>"""

def version(text):
    """Changes whenever the file does, so browsers never pair new pages with an old cached copy."""
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


# A maroon tile with an orange curve through sample points
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='6' fill='%23861f41'/%3E"
           "%3Cpath d='M5 23C12 23 13 9 27 9' fill='none' stroke='%23e5751f' stroke-width='3'/%3E"
           "%3Cg fill='white'%3E%3Ccircle cx='6' cy='23' r='2.6'/%3E%3Ccircle cx='15.500' cy='16' r='2.6'/%3E"
           "%3Ccircle cx='26' cy='9' r='2.6'/%3E%3C/g%3E%3C/svg%3E")

def page_shell(title, active, body, description="", fmt=None):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)} · Numerical Methods</title>
<meta name="description" content="{esc(description)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@700;800&amp;family=Red+Hat+Text:wght@400;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/style.css?v={version(CSS)}">
<link rel="icon" href="{FAVICON}">
<meta name="theme-color" content="#861f41">
<script>try{{if(localStorage.getItem("nm-sidebar")==="closed")document.documentElement.classList.add("nav-closed")}}catch(e){{}}</script>
<script src="assets/progress.js?v={version(PROGRESS_JS)}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <button type="button" id="nav-toggle" aria-controls="sidebar" aria-expanded="true"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M2 4H18M2 10H18M2 16H18"/></svg><span>Contents</span></button>
  <a class="brand" href="index.html">Numerical&nbsp;Methods</a>
  {TOP_LINKS}
</header>
<div class="frame">
{sidebar(active)}
<div class="content">
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>Lecture videos by Jaisohn Kim — <a href="{CHANNEL}" target="_blank" rel="noopener">youtube.com/@jaisohnkim</a>.</p>
    <p class="footlinks"><a href="index.html#feedback">Send feedback</a></p>
  </div>
</footer>
</div>
</div>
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
            f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(text)}</a><span class="kind">Reading</span></li>')

def render_video(t):
    href, direct = video_link(t)
    cls = "" if direct else " class=\"search\""
    title_attr = "" if direct else ' title="Opens a search for this exact lecture title on the channel"'
    length = f" {runtime([t])}" if direct else ""
    return f'<li>{checkbox(video_id(t), t)}<a href="{href}"{cls}{title_attr} target="_blank" rel="noopener">{esc(t)}</a><span class="kind">Video{length}</span></li>'

def render_steps(steps):
    items = [render_reading(x) if isinstance(x, tuple) else render_video(x) for x in steps]
    return "<ul class=\"videos\">\n" + "\n".join(items) + "\n</ul>"

def render_files(groups):
    """Headed lists of downloadable files. .m files download; PDFs open in a new tab."""
    parts = ['<div class="filegroups">']
    for heading, files in groups:
        parts.append(f'<div class="col files"><h4>{esc(heading)}</h4><ul>')
        for text, url in files:
            attrs = 'target="_blank" rel="noopener"' if url.endswith(".pdf") else "download"
            parts.append(f'<li><a href="{esc(url)}" {attrs}>{esc(text)}</a></li>')
        parts.append('</ul></div>')
    parts.append('</div>')
    return "\n".join(parts)

def card_head(label, topic, extra=""):
    subtitle = f' <span class="topic">{esc(topic)}</span>' if topic else ""
    return f'<header><h3><span class="dayname">{esc(label)}</span>{subtitle}</h3>{extra}</header>'

def render_card(heading, lessons, note=None, topic=None):
    """One card: a day in the 6-week format, or a lesson in the 15-week format."""
    merged = {k: [x for l in lessons for x in l.get(k, [])] for k in ("files", "solutions", "steps")}
    videos = [x for x in merged["steps"] if isinstance(x, str)]
    length = f'<p class="dur">{runtime(videos)} of video</p>' if videos else ""
    parts = ['<article class="day">', card_head(heading, topic, length)]
    if note:
        parts.append(f'<p class="note">{esc(note)}</p>')
    if merged["files"]:
        parts.append(render_files(merged["files"]))
    if merged["solutions"]:
        parts.append('<details class="solutions"><summary>Show solutions</summary>')
        parts.append(render_files(merged["solutions"]))
        parts.append('</details>')
    if merged["steps"]:
        parts.append(render_steps(merged["steps"]))
    parts.append('</article>')
    return "\n".join(parts)

def render_homework(fmt, num):
    hw = HOMEWORK.get((fmt, num))
    if hw:
        body = (render_files(hw["files"]) + '\n<details class="solutions"><summary>Show solutions</summary>\n'
                + render_files(hw["solutions"]) + '\n</details>')
    else:
        body = '<p class="note">No homework this week. Use the time to prepare for the exam.</p>'
    return f'<article class="day homework">\n{card_head("Homework", f"Week {num} assignment" if hw else None)}\n{body}\n</article>'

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
    return ('<section class="objectives">\n<h2>Learning Objectives</h2>\n'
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
    return f'<p class="formats" aria-label="Schedule format">{"".join(out)}</p>'

def render_week(fmt, w):
    label, prefix, weeks = FORMATS[fmt]
    num, total = w["num"], len(weeks)
    name, kind = WEEK_NAMES[fmt][num - 1]
    prev = f'<a href="{prefix}{num-1}.html" class="prevnext">← Week {num-1}</a>' if num > 1 else '<span></span>'
    nextw = f'<a href="{prefix}{num+1}.html" class="prevnext">Week {num+1} →</a>' if num < total else '<span></span>'
    callout = f'<p class="callout">{esc(w["callout"])}</p>' if w.get("callout") else ""
    if "days" in w:
        cards = [render_card(d["date"], [LESSONS[n] for n in d["lessons"]], d.get("note"),
                             "; ".join(LESSONS[n]["title"] for n in d["lessons"])) for d in w["days"]]
    else:
        cards = day_cards(w, w.get("daynames", ["Monday", "Wednesday", "Friday"]))
    progress = '<p class="progress" data-page-progress></p>' if week_ids(w) else ""
    cards_html = "\n".join(cards + [render_homework(fmt, num)])
    body = f"""
<div class="paper-band">
<div class="wrap weekhead">
<div class="card">
{format_switch(fmt, w)}
<h1>Week {num}: {esc(name)}</h1>
<p class="blurb">{esc(w['blurb']).strip()}</p>
</div>
{art(kind)}
</div>
</div>
<div class="wrap">
{callout}
<div class="weekbody">
<aside>
{progress}
{render_objectives(w)}
</aside>
<div class="days">
{cards_html}
</div>
</div>
<div class="weeknav">{prev}{nextw}</div>
</div>
"""
    return page_shell(f"Week {num} ({label})", f"{prefix}{num}.html", body,
                      description=f"Week {num} reading and lecture schedule for Numerical Methods, {label} format.", fmt=fmt)

def render_feedback():
    if not FEEDBACK_FORM_ID:
        return ""
    return f"""
<section id="feedback">
  <h2>Feedback</h2>
  <div>
  <p>Found a broken link, a mistake, or something that could be clearer? Send me a note.</p>
  <form class="feedback" action="https://formspree.io/f/{esc(FEEDBACK_FORM_ID)}" method="POST">
    <label for="fb-name">Your Name</label>
    <input id="fb-name" type="text" name="name" autocomplete="name" required>
    <label for="fb-email">Email</label>
    <input id="fb-email" type="email" name="email" autocomplete="email" aria-describedby="fb-email-help" required>
    <p class="help" id="fb-email-help">This will help me respond to your message by email.</p>
    <label for="fb-message">Message</label>
    <textarea id="fb-message" name="message" rows="3" aria-describedby="fb-message-help" required></textarea>
    <p class="help" id="fb-message-help">What would you like to discuss?</p>
    <input type="text" name="_gotcha" class="trap" tabindex="-1" autocomplete="off" aria-hidden="true">
    <button type="submit">Submit</button>
  </form>
  </div>
</section>
"""

def render_index():
    grids = {}
    for key, (label, prefix, weeks) in FORMATS.items():
        cards = []
        for w in weeks:
            ids = week_ids(w)
            status = f'<p class="progress" data-ids="{esc(json.dumps(ids))}"></p>' if ids else ""
            topics = "; ".join(LESSONS[n]["title"] for n in week_lessons(w))
            name, kind = WEEK_NAMES[key][w["num"] - 1]
            topics = "" if topics == name else f'<p class="topics">{esc(topics)}</p>'
            cards.append(f"""
      <li><a href="{prefix}{w['num']}.html">
        {art(kind)}
        <h3><span>Week {w['num']}</span> {esc(name)}</h3>
        {topics}
        {status}
      </a></li>""")
        grids[key] = "".join(cards)
    body = f"""
<section class="hero paper-band">
  <div class="wrap">
    <div class="card">
      <h1>Numerical Methods Course</h1>
      <p class="lede">This free online course teaches Numerical Methods with MATLAB through video lectures, readings, homework, and exams.</p>
      <p class="who"><strong>Audience:</strong> first- and second-year engineering students who have taken introductory MATLAB
      and linear algebra. Take differential equations before or alongside it.</p>
      <p><strong>About the author:</strong> I'm Dr. Jaisohn Kim. I taught this course at Virginia Tech from 2019 to 2024 as
      ME 2004: Engineering Analysis Using Numerical Methods. I now work at MathWorks, the company that develops MATLAB
      and Simulink. I also have a free
      <a href="https://tjkim96.github.io/intro-to-simulink/index.html">Intro to Simulink course</a>.</p>
      <p><em>Currently taking ME 2004 at Virginia Tech? Your schedule, topics, and materials may differ, so follow your
      instructor's guidance.</em></p>
      <p class="actions"><a class="button" href="#schedule">See the schedule</a></p>
    </div>
    <div class="side">
  <figure class="shot">
    <a href="https://www.youtube.com/watch?v=NxTFpE16Fzk" target="_blank" rel="noopener">
      <img src="https://i.ytimg.com/vi/NxTFpE16Fzk/maxresdefault.jpg" width="1280" height="690"
           alt="A three-member truss diagram and its moment equations beside a MATLAB plot of the member and reaction forces"></a>
    <figcaption>From the lecture Truss (2/2): solving for the forces in a truss.</figcaption>
  </figure>
<section class="card steps" aria-labelledby="how">
  <h2 id="how">How to Take This Course</h2>
  <ol>
    <li>Each week, work down the list: <strong>readings</strong> first, then the <strong>lectures</strong> they prepare you for.</li>
    <li>Do the <strong>homework</strong> at the bottom of the week's page.</li>
    <li><strong>Check off</strong> items as you go. Progress is saved only in this browser.</li>
  </ol>
  <p><strong>Textbooks:</strong> this course uses two free, openly licensed books.</p>
  <ul>
    <li><a href="https://open.oregonstate.education/matlab/" target="_blank" rel="noopener">Zero to MATLAB</a>
      by Adam L. Lambert (<a href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank" rel="noopener">CC BY-NC 4.0</a>)</li>
    <li><a href="http://www.ohiouniversityfaculty.com/youngt/IntNumMeth/" target="_blank" rel="noopener">Introduction to Numerical
      Methods and Matlab Programming for Engineers</a> by Todd Young and Martin J. Mohlenkamp
      (<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>)</li>
  </ul>
</section>
    </div>
  </div>
</section>

<div class="schedules" id="schedule">
<div class="wrap">
  <div class="switch" role="group" aria-label="Choose a schedule" hidden>
    <button type="button" data-show="weeks-6">6 weeks</button>
    <button type="button" data-show="weeks-15">15 weeks</button>
  </div>
  <section id="weeks-6">
    <h2>6-week schedule</h2>
    <p>Based on a compressed summer session. Both schedules use the same content, and your checkmarks carry over.</p>
    <ol class="weekcards">{grids["6"]}
    </ol>
  </section>
  <section id="weeks-15">
    <h2>15-week schedule</h2>
    <p>Based on a full semester. Both schedules use the same content, and your checkmarks carry over.</p>
    <ol class="weekcards">{grids["15"]}
    </ol>
  </section>
  <p><button type="button" id="reset-progress">Reset my progress</button></p>
</div>
</div>

<div class="wrap home">{render_feedback()}</div>
"""
    return page_shell("Home", "index.html", body,
                       description="A free numerical methods and MATLAB course, derived from Virginia Tech's "
                                    "Numerical Methods, organized week by week with readings and lecture videos.")

CSS = """
:root{
  color-scheme:light;
  --grid:#ecd3db; --head:56px; --maroon:#861f41; --maroon-deep:#641530; --orange:#e5751f; --rust:#a8480b;
  --ink:#231f20; --muted:#5d5e62; --line:#dcdad8; --stone:#f4f3f2; --white:#fff;
  --radius:6px;
}
*{box-sizing:border-box;}
html{scroll-behavior:smooth;scroll-padding-top:var(--head);-webkit-text-size-adjust:100%;}
body{margin:0;background:var(--white);color:var(--ink);line-height:1.6;
  font-family:"Red Hat Text","Segoe UI",-apple-system,BlinkMacSystemFont,Roboto,"Helvetica Neue",Arial,sans-serif;}
.wrap{max-width:1160px;margin:0 auto;padding:0 32px;}
a{color:var(--maroon);text-underline-offset:0.18em;}
a:hover{color:var(--maroon-deep);}
:focus-visible{outline:3px solid var(--orange);outline-offset:2px;}
h1,h2,h3{font-family:"Red Hat Display","Segoe UI",sans-serif;line-height:1.2;margin:0;text-wrap:balance;}
h1{font-size:2.35rem;line-height:1.08;font-weight:800;color:var(--maroon);}
h2{font-size:1.4rem;letter-spacing:-0.01em;}

/* Header, sidebar, and page frame */
.skip{position:absolute;left:-999px;}
.skip:focus{left:8px;top:8px;z-index:5;background:var(--white);padding:8px 14px;}
.site-header{position:sticky;top:0;z-index:3;height:var(--head);display:flex;align-items:center;gap:16px;padding:0 20px;background:var(--white);border-bottom:1px solid var(--grid);}
.brand{font-family:"Red Hat Display","Segoe UI",sans-serif;font-weight:800;font-size:1.2rem;text-decoration:none;color:var(--maroon);}
#nav-toggle{display:flex;align-items:center;gap:9px;min-height:40px;padding:0 14px;font:inherit;font-size:0.95rem;font-weight:600;color:var(--maroon);background:var(--white);border:1px solid var(--maroon);border-radius:var(--radius);cursor:pointer;}
#nav-toggle:hover,#nav-toggle[aria-expanded=true]{background:#fbf3f5;}
#nav-toggle svg{width:17px;height:17px;stroke:currentColor;stroke-width:2;stroke-linecap:round;}
.top-links{position:static;display:flex;gap:24px;margin:0 0 0 auto;padding:0;border:0;background:none;overflow:visible;font-size:0.95rem;font-weight:600;}
.top-links a{padding:8px 0;white-space:nowrap;text-decoration:none;}
.top-links a:hover{text-decoration:underline;}
#links-toggle{display:none;min-height:40px;margin-left:auto;padding:0 14px;font:inherit;font-size:0.95rem;font-weight:600;color:var(--maroon);background:var(--white);border:1px solid var(--maroon);border-radius:var(--radius);cursor:pointer;}
#links-toggle:hover{background:#fbf3f5;}
.frame{display:flex;align-items:flex-start;}
.content{flex:1;min-width:0;}
main{container-type:inline-size;}
.sidebar{position:sticky;top:var(--head);flex:0 0 284px;height:calc(100vh - var(--head));overflow-y:auto;padding:18px 14px 32px;background:#fbf3f5;border-right:1px solid var(--grid);font-size:0.95rem;}
.nav-closed .sidebar{display:none;}
.sidebar a{display:flex;gap:10px;padding:7px 12px;line-height:1.35;color:var(--ink);text-decoration:none;border-radius:var(--radius);}
.sidebar a:hover{background:#f3dfe5;}
.sidebar a.active{background:var(--maroon);color:#fff;font-weight:600;}
.sidebar b{flex:0 0 1.4em;text-align:right;font-weight:600;color:var(--maroon);font-variant-numeric:tabular-nums;}
.sidebar .active b{color:#fff;}
.sidebar ol{list-style:none;margin:0 0 6px;padding:0;}
.sidebar summary{padding:9px 12px;margin-top:6px;font-weight:700;cursor:pointer;border-radius:var(--radius);}
.sidebar summary:hover{background:#f3dfe5;}
.sidebar summary::marker{color:var(--orange);}

/* Graph paper and line drawings */
.paper-band{background:var(--white) linear-gradient(var(--grid) 1px,transparent 1px) 0 0/24px 24px;border-bottom:3px solid var(--maroon);
  background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);}
.card{background:var(--white);padding:28px;}
.art{display:block;width:100%;height:auto;background-color:var(--white);
  background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:16px 16px;}
.art *{vector-effect:non-scaling-stroke;}
.art .m,.art .o,.art .axis,.art .dash{fill:none;stroke-width:3;stroke-linejoin:round;stroke-linecap:round;}
.art .m{stroke:var(--maroon);}
.art .o{stroke:var(--orange);}
.art .axis{stroke:#6b5a60;stroke-width:1.5;}
.art .dash{stroke:#6b5a60;stroke-width:1.5;stroke-dasharray:5 5;}
.art .mf{fill:var(--maroon);}
.art .of,.art .dot{fill:var(--orange);}
.art .dot{stroke:var(--white);stroke-width:1.5;}
.art .slab{fill:#f6c59d;stroke:var(--orange);stroke-width:1.5;}
.art .paper{fill:var(--white);stroke:var(--maroon);stroke-width:2.5;}
.art .fx{fill:#fff;font:italic 600 28px Georgia,serif;text-anchor:middle;}

/* Home page */
.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center;padding-top:44px;padding-bottom:44px;}
.hero h1{font-size:clamp(2.2rem,5cqi,3.3rem);line-height:1.03;}
.lede{font-size:1.2rem;line-height:1.45;margin:18px 0 24px;}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin:0;}
.button{display:inline-block;padding:11px 20px;font-weight:600;text-decoration:none;border:2px solid var(--maroon);border-radius:var(--radius);background:var(--maroon);color:#fff;}
.button:hover{background:var(--maroon-deep);color:#fff;}
.button.second{background:var(--white);color:var(--maroon);}
.button.second:hover{background:#fbf3f5;}
.shot{margin:1.4em 0;}
.shot img{display:block;width:100%;height:auto;aspect-ratio:1280/690;object-fit:cover;object-position:top;border:1px solid var(--line);border-radius:var(--radius);}
.shot figcaption{font-size:0.9rem;line-height:1.45;color:var(--muted);margin-top:8px;}
.hero .shot{margin:0;}
.hero .shot img{border-color:#dfc3cc;}
.hero .wrap{align-items:start;}
.hero .card p,.hero .card ul{margin:0 0 14px;}
.hero .card .lede{margin:18px 0;}
.hero .card ul{padding-left:1.2em;}
.hero .card ul li{margin-bottom:6px;}
.hero .card li::marker{color:var(--maroon);}
.hero .card .actions{margin-top:22px;}
.hero .card>:last-child{margin-bottom:0;}
.hero .shot figcaption{display:inline-block;margin-top:0;padding:8px 10px 0 0;background:var(--white);}
.side{display:grid;gap:24px;}
.steps ol{list-style:none;counter-reset:step;margin:16px 0 22px;padding:0;display:grid;gap:14px;}
.steps ol li{counter-increment:step;position:relative;padding-left:44px;}
.steps ol li::before{content:counter(step);position:absolute;left:0;top:0;width:30px;height:30px;line-height:30px;text-align:center;font-weight:700;color:#fff;background:var(--maroon);border-radius:50%;}
.switch{display:inline-flex;gap:4px;margin-top:28px;padding:4px;background:var(--white);border:1px solid var(--maroon);border-radius:999px;}
.switch[hidden]{display:none;}
.switch button{min-height:44px;padding:0 24px;font:inherit;font-weight:600;color:var(--maroon);background:none;border:0;border-radius:999px;cursor:pointer;}
.switch button[aria-pressed=true]{color:#fff;background:var(--maroon);}
.footlinks{display:flex;flex-wrap:wrap;gap:6px 24px;}
.site-footer .footlinks{margin-top:14px;}
.home section{display:grid;grid-template-columns:200px minmax(0,1fr);gap:12px 40px;padding:36px 0;border-bottom:1px solid var(--line);}
.home section:last-child{border-bottom:0;}
.home section>div{max-width:70ch;}
.home section>div>:first-child{margin-top:0;}
.home section>div>:last-child{margin-bottom:0;}
.howto{padding-left:1.3em;}
.howto li{margin-bottom:0.45em;}
.howto li::marker{color:var(--maroon);font-weight:600;}
.feedback{display:grid;padding:36px 40px;border:16px solid var(--stone);border-radius:24px;background:var(--white);}
.feedback label{margin-top:24px;}
.feedback label:first-child{margin-top:0;}
.feedback input,.feedback textarea{width:100%;margin-top:8px;font:inherit;color:inherit;border:1px solid #8f8a8b;background:var(--white);}
.feedback input{height:50px;padding:0 22px;border-radius:25px;}
.feedback textarea{min-height:90px;padding:12px 18px;border-radius:14px;resize:vertical;}
.feedback .help{margin:8px 0 0;font-size:0.92rem;color:var(--muted);}
.feedback .trap{display:none;}
.feedback button{justify-self:end;margin-top:28px;padding:12px 34px;font:inherit;font-weight:600;color:#fff;background:var(--rust);border:0;border-radius:999px;cursor:pointer;}
.feedback button:hover{background:#873a08;}
.schedules{background:#fbf3f5;border-top:1px solid var(--grid);padding:16px 0 48px;}
.schedules section{padding-top:32px;scroll-margin-top:0;}
.schedules section>p{margin:6px 0 0;color:var(--muted);}
.weekcards{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:20px;}
.weekcards a{display:flex;flex-direction:column;height:100%;background:var(--white);border:1px solid #dfc3cc;border-radius:var(--radius);overflow:hidden;text-decoration:none;color:var(--ink);}
.weekcards a:hover{border-color:var(--maroon);box-shadow:0 0 0 1px var(--maroon);}
.weekcards .art{border-bottom:1px solid #dfc3cc;}
.weekcards h3{padding:14px 18px 0;font-size:1.15rem;}
.weekcards h3 span{display:block;font-size:0.95rem;color:var(--maroon);margin-bottom:2px;}
.weekcards p{margin:6px 18px 0;}
.weekcards .progress{margin-top:auto;padding-top:12px;}
.weekcards a>:last-child{margin-bottom:18px;}
.topics{font-size:0.95rem;line-height:1.45;color:var(--muted);}
.progress{color:var(--muted);font-size:0.88rem;font-variant-numeric:tabular-nums;}
.progress::after{content:"";display:block;height:5px;margin-top:5px;border-radius:3px;
  background:linear-gradient(var(--orange),var(--orange)) 0 0/calc(var(--done,0)*100%) 100% no-repeat #e4e1df;}
#reset-progress{font:inherit;font-size:0.95rem;padding:8px 16px;margin-top:16px;border:1px solid #a9a6a4;border-radius:var(--radius);background:var(--white);color:var(--ink);cursor:pointer;}
#reset-progress:hover{border-color:var(--maroon);color:var(--maroon);}

/* Week pages */
.weekhead{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:32px;align-items:center;padding-top:32px;padding-bottom:32px;}
.weekhead .card{padding:22px 26px;}
.weekhead .art{border:2px solid var(--maroon);}
.formats{display:inline-flex;margin:0 0 14px;border:1px solid var(--maroon);border-radius:var(--radius);overflow:hidden;font-size:0.9rem;font-weight:600;}
.formats a,.formats span{padding:6px 16px;text-decoration:none;}
.formats a:hover{background:#fbf5f7;}
.formats a:focus-visible{outline-offset:-3px;}
.formats .on{background:var(--maroon);color:#fff;}
.blurb{max-width:75ch;margin:12px 0 0;}
.callout{background:#fdf1e7;border:1px solid #f0c39d;border-radius:var(--radius);padding:12px 16px;margin:20px 0 0;}
.weekbody{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:32px;align-items:start;margin-top:32px;}
.weekbody aside{order:2;background:#fbf3f5;border-radius:var(--radius);padding:22px 24px;}
aside .progress{margin:0 0 22px;font-size:0.95rem;}
.objectives h2{font-size:1.1rem;}
.objectives p{margin:8px 0;color:var(--muted);font-size:0.95rem;}
.objectives ul{margin:0;padding-left:1.1em;font-size:0.95rem;line-height:1.5;}
.objectives li{margin-bottom:0.5em;}
.objectives li::marker{color:var(--maroon);}
.days{display:flex;flex-direction:column;gap:24px;}
.day{border:1px solid var(--line);border-radius:var(--radius);padding:20px 24px;}
.day header{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;margin-bottom:12px;}
.day h3{font-size:1.18rem;}
.dayname{display:block;color:var(--maroon);}
.day h3 .topic{display:block;margin-top:4px;font-size:1rem;font-weight:400;line-height:1.4;color:var(--ink);}
.dur{margin:0;color:var(--muted);font-size:0.9rem;white-space:nowrap;font-variant-numeric:tabular-nums;}
.day .note{color:var(--muted);margin:0 0 8px;}
.day ul{list-style:none;margin:0;padding:0;}
.videos li{display:flex;align-items:flex-start;gap:12px;padding:9px 0;border-top:1px solid #ebe9e7;}
.videos li input{width:1.1rem;height:1.1rem;margin:0.24em 0 0;flex:none;accent-color:var(--maroon);cursor:pointer;}
.videos li a{flex:1;min-width:0;text-decoration:none;}
.videos li a:hover{text-decoration:underline;}
.kind{flex:none;color:var(--muted);font-size:0.88rem;line-height:1.82;font-variant-numeric:tabular-nums;}
.reading .kind{color:var(--rust);}
.videos li.done a{color:var(--muted);text-decoration:line-through;}
.videos li a.search::after{content:" (search)";font-size:0.8em;color:var(--muted);}
.filegroups{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px 24px;}
.files h4{margin:0 0 4px;font-size:0.95rem;}
.files li{padding:3px 0;overflow-wrap:anywhere;}
.homework{background:#fbf3f5;}
.solutions{margin-top:16px;border-top:1px solid var(--line);padding-top:10px;}
.solutions summary{cursor:pointer;color:var(--maroon);font-weight:600;padding:4px 0;}
.solutions .filegroups{margin-top:10px;}
.weeknav{display:flex;justify-content:space-between;gap:12px;margin:40px 0 56px;}
.prevnext{padding:10px 18px;border:1px solid var(--maroon);border-radius:var(--radius);text-decoration:none;font-weight:600;}
.prevnext:hover{background:var(--maroon);color:#fff;}

.site-footer{background:var(--maroon);color:#f3e4e9;font-size:0.9rem;padding:28px 0;}
.site-footer p{margin:0;max-width:80ch;}
.site-footer a{color:#fff;}

@container (max-width:860px){
  .hero .wrap,.home section,.weekbody{grid-template-columns:minmax(0,1fr);}
  .weekhead{grid-template-columns:minmax(0,1fr) 220px;}
  .home section{padding:28px 0;}
  .weekbody{gap:24px;}
  .weekbody aside{order:0;}
}
@container (max-width:640px){
  .feedback{padding:22px 18px;border-width:8px;}
  .weekhead{grid-template-columns:minmax(0,1fr);gap:18px;}
}
@media (max-width:1020px){
  #links-toggle{display:block;}
  .top-links{display:none;position:fixed;inset:calc(var(--head) + 6px) 18px auto auto;padding:8px;background:var(--white);border:1px solid var(--maroon);border-radius:var(--radius);box-shadow:0 8px 24px rgba(35,20,26,.18);}
  .top-links:popover-open{display:grid;gap:0;}
  .top-links a{padding:11px 14px;}
}
@media (max-width:900px){
  .sidebar,.nav-closed .sidebar{display:none;position:fixed;left:0;bottom:0;z-index:2;width:min(320px,86vw);height:auto;}
  .nav-open .sidebar{display:block;box-shadow:0 0 0 100vmax rgba(35,20,26,.5);}
  .sidebar a,.sidebar summary{padding-top:11px;padding-bottom:11px;}
}
@media (max-width:600px){
  .wrap{padding-left:18px;padding-right:18px;}
  h1{font-size:1.95rem;}
  .site-header{padding:0 18px;gap:12px;}
  #nav-toggle span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);}
  .card,.weekhead .card{padding:20px 18px;}
  .day{padding:18px 16px;}
  .day header{flex-direction:column;align-items:flex-start;gap:4px;}
  .videos li{padding:12px 0;}
  .videos li input{width:1.5rem;height:1.5rem;margin:1px 0 0;}
  .files li{padding:7px 0;}
}
@media (max-width:350px){.brand{font-size:1rem;}#nav-toggle{padding:0 10px;}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto;}}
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
    el.style.setProperty("--done", ids.length ? n / ids.length : 0);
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
  // Home page: show one schedule at a time and remember the choice
  var picks = Array.prototype.slice.call(document.querySelectorAll("[data-show]"));
  function show(id) {
    picks.forEach(function (b) {
      var on = b.dataset.show === id;
      b.setAttribute("aria-pressed", String(on));
      document.getElementById(b.dataset.show).hidden = !on;
    });
    try { localStorage.setItem("nm-schedule", id); } catch (e) {}
  }
  function fromHash() {
    var id = location.hash.slice(1);
    if (picks.some(function (b) { return b.dataset.show === id; })) { show(id); document.getElementById("schedule").scrollIntoView(); }
  }
  if (picks.length) {
    var last = null;
    try { last = localStorage.getItem("nm-schedule"); } catch (e) {}
    show(last === "weeks-15" ? last : "weeks-6");
    picks[0].parentNode.hidden = false;
    picks.forEach(function (b) { b.addEventListener("click", function () { show(b.dataset.show); }); });
    window.addEventListener("hashchange", fromHash);
    fromHash();
  }
  // Contents sidebar: open by default on wide screens (choice remembered), a drawer on small ones
  var root = document.documentElement, toggle = document.getElementById("nav-toggle"), side = document.getElementById("sidebar");
  var small = window.matchMedia("(max-width:900px)");
  function isOpen() { return small.matches ? root.classList.contains("nav-open") : !root.classList.contains("nav-closed"); }
  function sync() { toggle.setAttribute("aria-expanded", String(isOpen())); }
  function reveal() {
    var here = side.querySelector(".active");
    if (here && here.offsetTop > side.clientHeight - 60) side.scrollTop = here.offsetTop - side.clientHeight / 2;
  }
  function setOpen(open) {
    if (small.matches) root.classList.toggle("nav-open", open);
    else {
      root.classList.toggle("nav-closed", !open);
      try { localStorage.setItem("nm-sidebar", open ? "open" : "closed"); } catch (e) {}
    }
    sync();
    if (open) reveal();
  }
  toggle.addEventListener("click", function () { setOpen(!isOpen()); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && small.matches && isOpen()) { setOpen(false); toggle.focus(); }
  });
  document.addEventListener("click", function (e) {
    if (small.matches && isOpen() && !side.contains(e.target) && !toggle.contains(e.target)) setOpen(false);
  });
  small.addEventListener("change", function () { root.classList.remove("nav-open"); sync(); });
  reveal();
  sync();
  // Remember which schedule lists the reader closed
  var groups = Array.prototype.slice.call(side.querySelectorAll("[data-group]"));
  groups.forEach(function (g) {
    g.addEventListener("toggle", function () {
      var closed = groups.filter(function (d) { return !d.open; }).map(function (d) { return d.dataset.group; });
      try { localStorage.setItem("nm-groups", JSON.stringify(closed)); } catch (e) {}
    });
  });
  // Small screens: close the Links menu once a link is chosen
  var links = document.getElementById("top-links");
  links.addEventListener("click", function (e) {
    if (e.target.closest("a") && links.hidePopover && links.matches(":popover-open")) links.hidePopover();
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

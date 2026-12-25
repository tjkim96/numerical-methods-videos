# -*- coding: utf-8 -*-
"""Homework problem statements. In the text, $...$ is inline math, $$...$$ is a centred
equation (matplotlib mathtext), `...` is code, and \\$ is a dollar sign."""

PROBLEMS = {}

def problem(key, title, body, answers="", files=(), solutions=None, template=True):
    """files: data files needed. A template is added to the list automatically."""
    files = ([f"{key}_Template.m"] if template else []) + list(files)
    PROBLEMS[key] = dict(title=title, body=body, answers=answers, files=files,
                         solutions=solutions if solutions is not None else [f"{key}_Solution.m"])

def table(rows):
    return "<table>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"

def mat(text):
    """A bracketed matrix from MATLAB-style text such as '2 1; 4 2'."""
    rows = "".join("<tr>" + "".join(f"<td>{v.replace('-', '&minus;')}</td>" for v in r.split()) + "</tr>"
                   for r in text.split(";"))
    return f'<table class="mx">{rows}</table>'

def figure(svg, caption):
    return f"<figure>{svg}<figcaption>{caption}</figcaption></figure>"

def resistor(x, y, label, vertical=False):
    if vertical:
        return f'<rect x="{x-9}" y="{y-24}" width="18" height="48" fill="#fff"/><text x="{x+14}" y="{y+5}">{label}</text>'
    return f'<rect x="{x-24}" y="{y-9}" width="48" height="18" fill="#fff"/><text x="{x-8}" y="{y-15}">{label}</text>'

def svg(w, h, body):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Times New Roman" font-size="15" '
            f'stroke="#000" fill="none" stroke-width="1.5"><style>text{{fill:#000;stroke:none}}</style>{body}</svg>')

def ladder():
    b = '<path d="M40 60 H450 M40 60 V110 M40 150 V200 H450"/><circle cx="40" cy="130" r="20"/>'
    b += '<text x="34" y="127">+</text><text x="36" y="143">-</text><text x="4" y="112">Vs</text>'
    b += resistor(100, 60, "R1") + resistor(235, 60, "R3") + resistor(385, 60, "R5")
    for x, r, v in [(170, "R2", "V1"), (310, "R4", "V2"), (450, "R6", "V3")]:
        b += f'<path d="M{x} 60 V200"/>' + resistor(x, 130, r, True)
        b += f'<circle cx="{x}" cy="60" r="4" fill="#000"/><text x="{x-7}" y="48">{v}</text>'
    b += '<path d="M240 200 v14 M222 214 h36 M230 220 h20"/>'
    return svg(500, 230, b)

def tanks():
    def arrow(d):
        return f'<path d="{d}" marker-end="url(#a)"/>'
    b = ('<defs><marker id="a" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">'
         '<path d="M0 0 L9 4.5 L0 9 z" fill="#000" stroke="none"/></marker></defs>')
    for x, n in [(100, 1), (240, 2), (380, 3)]:
        b += f'<rect x="{x}" y="70" width="70" height="60"/><text x="{x+22}" y="105">Tank {n}</text>'
    b += arrow("M20 100 H98") + '<text x="22" y="92">6, c<tspan baseline-shift="sub" font-size="11">a</tspan></text>'
    b += arrow("M170 100 H238") + '<text x="200" y="92">8</text>'
    b += arrow("M310 100 H378") + '<text x="340" y="92">9</text>'
    b += arrow("M450 100 H530") + '<text x="488" y="92">9</text>'
    b += arrow("M275 20 V68") + '<text x="283" y="40">1, clean water</text>'
    b += arrow("M415 20 V68") + '<text x="423" y="40">2, c<tspan baseline-shift="sub" font-size="11">b</tspan></text>'
    b += arrow("M415 130 V165 H135 V132") + '<text x="270" y="182">2</text>'
    return svg(550, 190, b)

def beam():
    b = ('<path d="M40 60 H460" stroke-width="6"/><path d="M40 64 l-14 24 h28 z M460 64 l-14 24 h28 z"/>'
         '<path d="M180 10 V54 M172 44 l8 12 l8 -12"/><text x="188" y="24">W</text>'
         '<path d="M40 108 H180 M40 102 v12 M180 102 v12"/><text x="106" y="128">a</text>'
         '<path d="M40 144 H460 M40 138 v12 M460 138 v12"/><text x="248" y="164">L</text>')
    return svg(500, 172, b)

# ---------------------------------------------------------------- Week 1
problem("MatrixBasics", "Matrix Dimensions and Operations", r"""
<p>Do this problem by hand. You may use MATLAB afterwards to check your answers. Consider:</p>
<div class="row">$A =$ """ + mat("2 -1; 0 4; 3 5") + r""" &emsp; $B =$ """ + mat("1; -2") + r""" &emsp;
$C =$ """ + mat("6 0 -3; 1 2 2") + r"""</div>
<ol><li>Give the dimensions of $A$, $B$, and $C$.</li>
<li>Compute `A*B`, `A'.*C`, `C*A`, and `B'*C`. The apostrophe means transpose.</li>
<li>Identify which of `A + C`, `B*A`, and `A*C'` are illegal and explain why.</li></ol>""",
    answers="<p>`C*A` is a 2-by-2 matrix whose first row is [3 -21].</p>", template=False)

problem("DailyEnergy", "Household Energy Use", r"""
<p>A homeowner recorded the electricity used on every fifth day of one year. The file `energy_data.csv` holds
the day of the year (1-365) and the energy used that day (kWh). A utility suggests the seasonal model</p>
$$E(t) = E_{avg} + E_{amp}\cos\left(\omega (t - t_{peak})\right), \qquad \omega = 2\pi/365$$
<p>with $E_{avg} = 24$ kWh, $E_{amp} = 7$ kWh, and $t_{peak} = 200$ days. Write a script which:</p>
<ol><li>Reads the data with `readmatrix()`, then prints the mean, maximum, and minimum daily use with
`fprintf()` to two decimal places, including the days on which the maximum and minimum occur.</li>
<li>Computes the model at the same days, without hard-coding the number of data points, and the
root-mean-square difference between the model and the data.</li>
<li>Plots the data as black circles and the model as a red line on one figure.</li>
<li>Describes how well the model matches and suggests reasons for any discrepancies.</li></ol>""",
    answers="<p>The mean daily use is about 24.0 kWh. The RMS difference is about 1.6 kWh.</p>", files=["energy_data.csv"])

problem("PendulumPeriod", "Pendulum Periods", r"""
<p>For small swings, the period $T$ (s) of a pendulum of length $L$ (m) is</p>
$$T = 2\pi\sqrt{L/g}$$
<ol><li>Create a column vector of lengths from 0.1 to 2 m in steps of 0.1 m and a row vector of
$g = [9.81,\ 3.72,\ 1.62]$ m/s$^2$ (Earth, Mars, Moon). In <u>one statement and without loops</u>, compute a
matrix holding $T$ for every combination. Print the three periods for $L = 1$ m.</li>
<li>Plot $T$ versus $L$ for all three on one figure.</li>
<li>How does the period depend on length and on gravity? Answer in a comment.</li></ol>""",
    answers="<p>A 1 m pendulum on Earth has a period of about 2.01 s.</p>")

# ---------------------------------------------------------------- Week 2
problem("Nilakantha", r"Approximating $\pi$", r"""
<p>The Nilakantha series is</p>
$$\pi = 3 + \frac{4}{2\cdot3\cdot4} - \frac{4}{4\cdot5\cdot6} + \frac{4}{6\cdot7\cdot8} - \cdots$$
<ol><li>Use a `while` loop to add terms until the absolute difference between your approximation and MATLAB's
`pi` is less than $10^{-6}$.</li>
<li>Print the approximation to 8 decimal places and the number of terms required.</li>
<li>Repeat with the Leibniz series $\pi = 4(1 - 1/3 + 1/5 - 1/7 + \cdots)$ and compare.</li></ol>""",
    answers="<p>The Nilakantha series needs 62 terms after the leading 3.</p>")

problem("BatteryDischarge", "Battery Discharge", r"""
<p>`BatteryData.mat` contains the time `t` (min) and terminal voltage `V` (V) of a battery discharging at
constant current. Load it with `load('BatteryData.mat')`.</p>
<ol><li>Plot voltage versus time, with a horizontal line at 3.3 V.</li>
<li>Using loops and `if` statements, find: the first time the voltage falls below 3.3 V; the total time the
voltage is between 3.6 and 3.9 V (inclusive); and the mean voltage of the samples in that band.</li>
<li>Compute the same three quantities <u>without</u> loops or `if` statements, using logical indexing, and
confirm that the answers agree.</li></ol>""",
    answers="<p>The voltage first falls below 3.3 V at 161.5 min.</p>", files=["BatteryData.mat"])

# ---------------------------------------------------------------- Week 3
problem("RidePower", "Cycling Power Zones", r"""
<p>Cyclists measure training intensity with a power meter. Consider four zones:</p>""" +
    table([["Zone", "Description", "Power (W)"], ["1", "Recovery", "below 150"], ["2", "Endurance", "150-199"],
           ["3", "Tempo", "200-259"], ["4", "Threshold and above", "260 and up"]]) + r"""
<p>`RideData.xlsx` has three sheets (`Ride 1`, `Ride 2`, `Ride 3`), each with time (s) and power (W) sampled
once per second.</p>
<h4>`analyzeRide` Function</h4>
<p>Complete the function at the end of the template:</p>
<pre>function [zone_time,is_endurance] = analyzeRide(P)</pre>
<p>`zone_time` is a four-element vector with the seconds spent in each zone. `is_endurance` is true if Zones 1
and 2 together make up at least 80% of the ride. You may not use `histcounts()`, `discretize()`, or similar
functions.</p>
<h4>Driver Script</h4>
<p>Use a loop to read each sheet with `readmatrix()` (see its documentation on choosing a sheet), call your
function, print the results, and make one figure per ride with two subplots: power versus time, and a bar chart
of `zone_time`.</p>""",
    answers="<p>Only Ride 1 is an endurance ride. Ride 2 spends 101 s in Zone 4.</p>", files=["RideData.xlsx"])

problem("SimpleBeam", "Simply Supported Beam with a Point Load", r"""
<p>A beam rests on supports at both ends and carries a load $W$ at distance $a$ from the left end.</p>""" +
    figure(beam(), "Figure 1: Simply supported beam.") + r"""
<p>With $b = L - a$, the deflection $y$ (positive upward) is</p>
$$y = -\frac{Wbx}{6LEI}\left(L^2 - b^2 - x^2\right), \qquad 0 \leq x \leq a$$
$$y = -\frac{Wa(L-x)}{6LEI}\left(L^2 - a^2 - (L-x)^2\right), \qquad a < x \leq L$$
<ol><li>Complete the function `y = simpleBeam(E,I,L,a,W,x)` in the template. It must accept a vector `x`.</li>
<li>Write at least two tests with `assert()` that come from the physics of the problem.</li>
<li>With the load at midspan, print the midspan deflection in mm.</li>
<li>Use a loop to plot the deflection for $a = 0.5$ to $3.5$ m in steps of 0.5 m on one figure, marking each
load location with a downward-pointing triangle.</li>
<li>Where should the load be to cause the largest deflection? How does the deflection change if $E$, $I$, or
$W$ is doubled? Support your answers with your code.</li></ol>""",
    answers="<p>With the load at midspan, the midspan deflection is about -4.17 mm.</p>")

# ---------------------------------------------------------------- Week 4
problem("EnergyBill", "A Tiered Electricity Bill", r"""
<p>A utility charges a \$12 monthly fee plus \$0.11 per kWh for the first 500 kWh, \$0.16 per kWh from 500 to
1000 kWh, and \$0.22 per kWh beyond 1000 kWh. Let $g$ run from 0 to 1500 kWh.</p>
<ol><li>Compute the bill $C(g)$ with a `for` loop and `if` statements.</li>
<li>Compute it with vectorized code using relational operators (no loops, `if`, or `heaviside`).</li>
<li>Compute it with `heaviside()`.</li>
<li>Plot all three on one figure, using different line styles.</li>
<li>Do the curves overlap? Use `assert()` to confirm it. What are the bills for 320, 750, and 1240 kWh?</li></ol>""",
    answers="<p>The bill for 750 kWh is \\$107.00.</p>")

problem("TaylorError", "Truncation and Roundoff Error", r"""
<p>The exponential function can be approximated by its Taylor series:</p>
$$e^x \approx \sum_{k=0}^{n-1} \frac{x^k}{k!}$$
<ol><li>Complete `expSeries(x,n)`. For $x = 2$, plot the percent error versus the number of terms
($n = 1$ to $100$) with `semilogy()`. How many terms give an error below 0.001%?</li>
<li>Repeat for $x = -20$. Does adding more terms fix the error? Is the remaining error truncation or roundoff
error? Explain.</li>
<li>Find a better way to compute $e^{-20}$ using the same series, and report its percent error.</li></ol>""",
    answers="<p>For $x = 2$, 11 terms give an error below 0.001%. For $x = -20$, the error with 100 terms is still above 100%.</p>")

# ---------------------------------------------------------------- Week 5
problem("RankCases", "Existence and Uniqueness", r"""
<p>Consider the systems $Ax = b$:</p>""" +
    table([["Case", "A", "b"], ["a", mat("2 1; 4 2"), mat("3; 6")], ["b", mat("2 1; 4 2"), mat("3; 5")],
           ["c", mat("1 -1; 2 3"), mat("1; 12")], ["d", mat("1 2 1; 0 1 -1; 1 3 0"), mat("4; 1; 5")]]) + r"""
<ol><li>By hand, sketch the row and column interpretations of <u>one</u> of Cases (a)-(c).</li>
<li>For every case, compute the rank of $A$ and of the augmented matrix $[A\ b]$.</li>
<li>State whether each system has no solution, one solution, or infinitely many, and give the solution(s).
`rref()` is helpful.</li></ol>""",
    answers="<p>Case (b) has no solution. Case (c) has the solution [3; 2].</p>", template=False)

problem("LadderCircuit", "A Resistor Network", r"""
<p>Consider the circuit below. Kirchhoff's current law says that the currents leaving each node sum to zero,
where the current through a resistor is the voltage difference across it divided by its resistance.</p>""" +
    figure(ladder(), "Figure 1: Ladder network.") + r"""
<ol><li>By hand, write the three node equations and put them in the form $AV = b$.</li>
<li>Complete `V = ladder(R,Vs)`, which solves for $[V_1; V_2; V_3]$ with the backslash operator. Solve for
$R = [100, 220, 150, 330, 180, 270]\ \Omega$ and $V_s = 12$ V.</li>
<li>Write at least two physically motivated `assert()` tests.</li>
<li>Vary $R_6$ from 50 to 1000 $\Omega$ and plot $V_3$. Explain the trend.</li></ol>""",
    answers="<p>$V_1$ is about 6.864 V.</p>")

# ---------------------------------------------------------------- Week 6
problem("MixingTanks", "Mixing Tanks", r"""
<p>Three well-mixed tanks hold a chemical at unknown concentrations $c_1$, $c_2$, $c_3$ (mg/m$^3$). The
numbers on the pipes are volumetric flow rates (m$^3$/s).</p>""" + figure(tanks(), "Figure 1: Tank system.") + r"""
<p>At steady state, the mass flow rate into each tank equals the mass flow rate out, where mass flow rate is
flow rate times concentration.</p>
<ol><li>By hand, write the three mass balances in the form $Ac = b$.</li>
<li>Solve with the matrix inverse for $c_a = 10$ and $c_b = 25$ mg/m$^3$.</li>
<li>Plot the three concentrations as $c_a$ varies from 0 to 30 mg/m$^3$ with $c_b = 25$. Interpret.</li>
<li>Using superposition, find how much each concentration changes if $c_a$ drops by 4 and $c_b$ rises by 10
mg/m$^3$, without solving for the new concentrations.</li></ol>""",
    answers="<p>$c_3$ is about 12.22 mg/m$^3$ in part 2.</p>")

problem("MatrixNorms", "Matrix Norms", r"""
<p>Let $A =$ """ + mat("1 2; b 3") + r""", where $b$ is a nonzero integer. By hand, find all values of $b$ for which
$\Vert A \Vert_1 > \Vert A \Vert_\infty$. Then check your answer in MATLAB with `norm()`.</p>""",
    answers="<p>There are two such values of $b$.</p>", template=False)

# ---------------------------------------------------------------- Week 7
problem("StoppingDistance", "Braking Distance", r"""
<p>A test driver measured the distance $d$ (m) needed to stop from speed $v$ (km/h):</p>""" +
    table([["v (km/h)", 20, 30, 40, 50, 60, 70, 80], ["d (m)", 6.2, 11.8, 18.9, 28.4, 38.7, 51.6, 65.3]]) + r"""
<ol><li>Use `fit()` to fit a straight line. Plot the fit over the data and report $R^2$.</li>
<li>Repeat with a quadratic.</li>
<li>Predict the stopping distance at 100 km/h with each fit.</li>
<li>What are the units of each coefficient? Which fit is better, and why, physically? How much do you trust
the prediction at 100 km/h?</li></ol>""",
    answers="<p>The linear fit has $R^2 \\approx 0.978$. The quadratic predicts about 98.7 m at 100 km/h.</p>")

problem("CapacitorFit", "Charging a Capacitor", r"""
<p>The voltage across a charging capacitor follows $V(t) = V_0(1 - e^{-t/\tau})$. Measurements are in
`CapacitorData.mat` (`t` in s, `V` in V).</p>
<ol><li>Plot the data.</li>
<li>Use `fittype()` and `fit()` to find $V_0$ and $\tau$. Report $R^2$ and plot the fitted curve.</li>
<li>Taking $V_0 = 9$ V, linearize the model and find $\tau$ with a straight-line fit to the points below 8.5 V.
Why might the two values of $\tau$ differ?</li>
<li>Predict when the voltage reaches 90% of $V_0$.</li></ol>""",
    answers="<p>$\\tau$ is about 1.59 s from the nonlinear fit.</p>", files=["CapacitorData.mat"])

problem("SteamInterp", "Interpolating a Steam Table", r"""
<p>Saturated water has the following properties:</p>""" +
    table([["T (&deg;C)", 100, 120, 140, 160, 180, 200],
           ["P (kPa)", 101.42, 198.67, 361.53, 618.23, 1002.8, 1554.9],
           ["h<sub>fg</sub> (kJ/kg)", 2256.4, 2202.1, 2144.3, 2082.0, 2014.2, 1939.8]]) + r"""
<ol><li>Complete the function `[Pi,hfgi] = steamProps(Ti,T,P,hfg,method)` using `interp1()`.</li>
<li>Estimate the pressure and $h_{fg}$ at 150 &deg;C with the `'linear'` and `'spline'` methods.</li>
<li>Plot the table points and both interpolated pressure curves. Which method do you trust more for pressure,
and why does it matter less for $h_{fg}$?</li></ol>""",
    answers="<p>Linear interpolation gives about 489.9 kPa at 150 &deg;C.</p>")

# ---------------------------------------------------------------- Week 9
problem("CosRoot", "Root Finding Table: Bisection", r"""
<p>Consider the equation $\cos(x) = x$.</p>
<ol><li>Plot $\cos(x)$ and $x$ on one figure and estimate the root. On another figure, plot
$f(x) = \cos(x) - x$, defined as an anonymous function.</li>
<li>Perform 3 iterations of the Bisection Method with $x_l = 0$ and $x_u = 2$, filling in the table below.</li>
<li>Repeat with $x_l = 0.5$ and $x_u = 1$. Which starting interval does better, and why?</li></ol>""" +
    table([["i", "x<sub>l</sub>", "x<sub>u</sub>", "x<sub>r</sub>", "f(x<sub>l</sub>)", "f(x<sub>u</sub>)",
            "f(x<sub>r</sub>)", "e<sub>a</sub> (%)"], [1, "", "", "", "", "", "", "-"],
           [2, "", "", "", "", "", "", ""], [3, "", "", "", "", "", "", ""]]) +
    "<p>Use MATLAB only for plotting and number crunching.</p>",
    answers="<p>For the interval [0, 2], $x_r = 0.75$ in iteration 3.</p>", template=False)

problem("DiodeCircuit", "Current in a Diode Circuit", r"""
<p>A source $V_s = 5$ V drives a resistor $R = 1000\ \Omega$ in series with a diode. The current $I$ satisfies</p>
$$V_s = IR + V_T \ln\left(\frac{I}{I_s} + 1\right)$$
<p>where $I_s = 10^{-12}$ A and $V_T = 0.02585$ V.</p>
<ol><li>Write $f(I) = 0$ as an anonymous function and plot it. What range of $I$ makes physical sense?</li>
<li>Complete `[root,n] = myBisection(f,xl,xu,tol)` and use it to find $I$ to within $10^{-9}$ A. Report the
current and the voltage across the diode.</li>
<li>Vary $R$ from 200 to 5000 $\Omega$ and plot the current. Comment on the trend.</li></ol>""",
    answers="<p>The current is about 4.43 mA for $R = 1000\\ \\Omega$.</p>")

# ---------------------------------------------------------------- Week 10
problem("NewtonTable", "Root Finding Table: Newton-Raphson", r"""
<p>Consider $\cos(x) = x$ again.</p>
<ol><li>Perform 3 iterations of the Newton-Raphson Method with $x_0 = 2$, filling in the table below.</li>
<li>Repeat with $x_0 = -1.4$. Explain what happens using a sketch of $f(x) = \cos(x) - x$.</li></ol>""" +
    table([["i", "x<sub>i+1</sub>", "e<sub>a</sub> (%)"], [1, "", ""], [2, "", ""], [3, "", ""]]),
    answers="<p>From $x_0 = 2$, $x_1 \\approx 0.7345$.</p>", template=False)

problem("PipeFriction", "Pipe Friction Factor", r"""
<p>For turbulent pipe flow, the Darcy friction factor $f$ satisfies the Colebrook equation:</p>
$$\frac{1}{\sqrt{f}} = -2\log_{10}\left(\frac{e/D}{3.7} + \frac{2.51}{Re\sqrt{f}}\right)$$
<p>$Re$ is the Reynolds number and $e/D$ is the relative roughness.</p>
<ol><li>Why can $f$ not be isolated by hand?</li>
<li>Complete `f = colebrook(Re,rr)` using `fzero()`. Find $f$ for $Re = 10^5$ and $e/D = 0.001$.</li>
<li>On log-log axes, plot $f$ versus $Re$ from 4000 to $10^8$ for $e/D = 0,\ 10^{-4},\ 10^{-3},\ 10^{-2}$.</li>
<li>Compare your figure with a Moody chart. What happens to $f$ at large $Re$ in rough pipes?</li></ol>""",
    answers="<p>$f \\approx 0.0222$ for part 2.</p>")

problem("RealGas", "Volume of a Real Gas", r"""
<p>The van der Waals equation relates the pressure $P$ (bar), molar volume $v$ (L/mol), and temperature $T$ (K)
of a real gas:</p>
$$\left(P + \frac{a}{v^2}\right)(v - b) = RT$$
<p>For carbon dioxide, $a = 3.640$ L$^2$ bar/mol$^2$, $b = 0.04267$ L/mol, and $R = 0.083145$ L bar/(mol K).</p>
<ol><li>At $T = 350$ K and $P = 40$ bar, find $v$ with `fzero()`. Use the ideal gas law $v = RT/P$ as the
initial guess, and compare the two values.</li>
<li>Repeat for $P$ from 1 to 100 bar and plot both the van der Waals and ideal volumes.</li>
<li>Where is the ideal gas law acceptable? Justify your answer with a percent difference.</li></ol>""",
    answers="<p>At 40 bar, $v \\approx 0.637$ L/mol.</p>")

# ---------------------------------------------------------------- Week 11
problem("StepSize", "Finite Difference Step Size", r"""
<p>Consider $f(x) = e^x \sin(x)$ at $x = 1$.</p>
<ol><li>Find the exact derivative analytically.</li>
<li>Approximate it with the forward, backward, and central differences for $h = 10^{-n}$, $n = 0$ to $14$.</li>
<li>On one `loglog()` figure, plot the percent error versus $h$ for all three.</li>
<li>Which $n$ is best for each scheme? Explain the shape of the curves, especially for very small $h$.</li></ol>""",
    answers="<p>The exact derivative is about 3.7560.</p>")

problem("Elevator", "Motion of an Elevator", r"""
<p>`elevator.csv` holds measurements of an elevator's height (m) every 0.5 s.</p>
<ol><li>Complete `dydx = finiteDiff(x,y)`: forward difference at the first point, backward at the last, central
elsewhere. Use it to compute the velocity.</li>
<li>Use it again to compute the acceleration.</li>
<li>Plot height, velocity, and acceleration in three subplots and report the maximum speed.</li>
<li>Describe the three phases of the ride. Why is the acceleration plot so much rougher than the height
plot?</li></ol>""",
    answers="<p>The maximum speed is about 2.0 m/s.</p>", files=["elevator.csv"])

problem("PulseIntegral", "Integral of a Pulse Train", r"""
<p>A signal $S(t)$ equals 3 for $1 < t < 3$, equals $-2$ for $4 < t < 5$, and is zero otherwise.</p>
<ol><li>By hand, sketch $S(t)$ and write it in terms of unit step functions.</li>
<li>By hand (graphically or analytically), find and sketch $F(t) = \int_0^t S(\tau)\,d\tau$.</li>
<li>Check both sketches by plotting them in MATLAB with `heaviside()`.</li></ol>""",
    answers="<p>$F(3.5) = 6$ and $F(6) = 4$.</p>", template=False)

# ---------------------------------------------------------------- Week 12
problem("RiverFlow", "River Discharge", r"""
<p>Hydrologists measured the depth $H$ and average velocity $U$ of a river at stations across its width. The
discharge is $Q = \int H(x)\,U(x)\,dx$. The data are in the template.</p>
<ol><li>Use `trapz()` to compute the cross-sectional area and the discharge.</li>
<li>Recompute the discharge using only the stations at $x = 0, 10, 20$ m, and report the percent error.</li>
<li>Use `cumtrapz()` to plot the cumulative discharge across the river. At what distance from the bank does
half of the flow occur?</li></ol>""",
    answers="<p>The area is 33.80 m$^2$.</p>")

problem("Harvesting", "Phase Portrait of a Harvested Population", r"""
<p>A fish population $P(t)$ that is harvested at a constant rate $H$ (fish per year) may be modeled by</p>
$$\frac{dP}{dt} = rP\left(1 - \frac{P}{K}\right) - H$$
<p>with $r = 0.8$ per year, $K = 1000$, and $H = 150$.</p>
<ol><li>By hand, sketch the phase portrait, find the fixed points, and classify their stability.</li>
<li>By hand, sketch the anticipated solutions for $P(0) = 200,\ 300,\ 600,\ 1000$.</li>
<li>By hand, find the largest harvest rate for which the population can survive.</li>
<li>Check your phase portrait with a MATLAB plot. (You may check the solutions with `ode45()` after Week 13.)</li></ol>""",
    answers="<p>The fixed points are at $P = 250$ and $P = 750$.</p>", template=False)

# ---------------------------------------------------------------- Week 13
problem("DrainingTank", "A Draining Tank", r"""
<p>Water drains from a tank through a small outlet. By Torricelli's law, the depth $h$ (m) satisfies</p>
$$\frac{dh}{dt} = -\frac{a}{A}\sqrt{2gh}, \qquad h(0) = h_0$$
<p>with tank area $A = 1.2$ m$^2$, outlet area $a = 0.002$ m$^2$, and $h_0 = 2$ m.</p>
<ol><li>Solve with `ode45()` and default tolerances from 0 to 350 s.</li>
<li>The exact solution is $h(t) = \left(\sqrt{h_0} - \frac{a}{A}\sqrt{g/2}\;t\right)^2$ until the tank is
empty. Plot both and report the largest error.</li>
<li>Set the relative and absolute tolerances to $10^{-8}$ with `odeset()`. How does the error change?</li>
<li>When does the depth reach 0.10 m?</li></ol>""",
    answers="<p>The depth reaches 0.10 m at about 297.5 s.</p>")

problem("Pendulum", "The Nonlinear Pendulum", r"""
<p>A pendulum of length $L = 1$ m obeys</p>
$$\ddot{\theta} + \frac{g}{L}\sin\theta = 0$$
<p>For small angles, $\sin\theta \approx \theta$ gives a linear equation.</p>
<ol><li>By hand, write both the nonlinear and linear equations as systems of first-order ODEs.</li>
<li>Solve both with `ode45()` from 0 to 10 s for initial angles of 10&deg; and 90&deg; with zero initial angular
velocity. Use tolerances of $10^{-8}$.</li>
<li>Plot the angle versus time, comparing the models in two subplots.</li>
<li>Estimate the period of each solution. When is the linear model acceptable?</li></ol>""",
    answers="<p>The nonlinear period for 90&deg; is about 2.37 s.</p>")

# ---------------------------------------------------------------- Week 14
problem("PredatorPrey", "Predator and Prey", r"""
<p>The Lotka-Volterra equations model prey $x$ and predators $y$:</p>
$$\dot{x} = ax - bxy, \qquad \dot{y} = cxy - dy$$
<p>Take $a = 1.1$, $b = 0.4$, $c = 0.1$, $d = 0.4$, $x(0) = 10$, and $y(0) = 5$.</p>
<ol><li>Solve from 0 to 50 years with `ode45()` (tolerances $10^{-6}$) and plot both populations.</li>
<li>Plot $y$ versus $x$. This is called a phase-plane plot.</li>
<li>By hand, find the nonzero equilibrium and mark it on your plot.</li>
<li>Study the effect of the prey growth rate with $a = 0.8,\ 1.1,\ 1.4$. Surprisingly, which population
benefits on average from faster-growing prey?</li></ol>""",
    answers="<p>The equilibrium is at 4 prey and 2.75 predators.</p>")

problem("Suspension", "Suspension Design", r"""
<p>One corner of a car is modeled as a mass $m = 300$ kg on a spring $k = 18000$ N/m and a damper $c$. The wheel
rolls up onto a curb of height $u = 0.05$ m at $t = 0$, and the body height $x$ obeys</p>
$$m\ddot{x} + c\dot{x} + kx = ku, \qquad x(0) = \dot{x}(0) = 0$$
<ol><li>Solve with `ode45()` for one value of $c$, using a time step of 0.001 s up to 3 s and tolerances of
$10^{-6}$.</li>
<li>Choose $c$ to satisfy all of these requirements: the body overshoots the curb height by no more than 20%;
it stays within 2% of $u$ after 1 s; and it first reaches $u$ within 0.36 s.</li>
<li>Sweep $c$ and report the full range of acceptable values.</li>
<li>Pick a final value, plot its response, and explain the trade-off you made.</li></ol>""",
    answers="<p>Acceptable damping values lie between roughly 2400 and 2800 N s/m.</p>")

# 15-week schedule: week number -> (topic, problems). Weeks 8 and 15 are exam weeks.
SETS = {
    1: ("MATLAB Fundamentals", ["MatrixBasics", "DailyEnergy", "PendulumPeriod"]),
    2: ("Flow Control", ["Nilakantha", "BatteryDischarge"]),
    3: ("Functions", ["RidePower", "SimpleBeam"]),
    4: ("Step Functions and Numerical Errors", ["EnergyBill", "TaylorError"]),
    5: ("Linear Algebra", ["RankCases", "LadderCircuit"]),
    6: ("Matrix Inverse and Norms", ["MixingTanks", "MatrixNorms"]),
    7: ("Regression and Interpolation", ["StoppingDistance", "CapacitorFit", "SteamInterp"]),
    9: ("Root Finding: Bisection", ["CosRoot", "DiodeCircuit"]),
    10: ("Root Finding: Newton-Raphson and fzero", ["NewtonTable", "PipeFriction", "RealGas"]),
    11: ("Numerical Differentiation and Pulses", ["StepSize", "Elevator", "PulseIntegral"]),
    12: ("Numerical Integration and Phase Portraits", ["RiverFlow", "Harvesting"]),
    13: ("Solving ODEs", ["DrainingTank", "Pendulum"]),
    14: ("Systems of ODEs and Design", ["PredatorPrey", "Suspension"]),
}

# 6-week schedule: homework number -> the 15-week sets it combines
SUMMER = {1: [1, 2], 2: [3, 4], 3: [5, 6, 7], 4: [9, 10], 5: [11, 12], 6: [13, 14]}

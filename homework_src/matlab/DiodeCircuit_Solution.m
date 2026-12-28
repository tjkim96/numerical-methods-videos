%% Current in a Diode Circuit
% Problem: Find the current in a circuit with a 5 V source, a resistor, and a diode in series.
% Solution: Write the voltage equation as f(I) = 0 and solve it with a bisection function.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

Vs = 5;                                 % Source voltage [V]
R = 1000;                               % Resistance [ohm]
Is = 1e-12;                             % Diode saturation current [A]
VT = 0.02585;                           % Thermal voltage [V]

% Move everything to one side so that the root of f is the current.
% log() is the natural logarithm in MATLAB.
f = @(I) I*R + VT*log(I/Is + 1) - Vs;

%% a) Plot
% Only currents from 0 to Vs/R = 5 mA make physical sense. At Vs/R, the resistor
% would use the entire source voltage and leave nothing for the diode.
fplot(f,[0 0.006]); grid on; yline(0); xlabel('I (A)'); ylabel('f(I) (V)')
title('Diode Circuit Root Finding Function')

%% b) Bisection
% The physical limits 0 and Vs/R bracket the root.
[I,n] = myBisection(f,0,Vs/R,1e-9);
% The diode voltage is what remains after the drop across the resistor.
fprintf('I = %.4f mA after %d iterations, diode voltage = %.4f V\n',1000*I,n,Vs - I*R)

%% c) Parameter study
Rv = 200:100:5000;                      % Resistances to try [ohm]
Iv = zeros(size(Rv));                   % Preallocate the currents [A]
for i = 1:length(Rv)
    % Redefine the function each time because an anonymous function stores the
    % value that R had when the function was created.
    g = @(I) I*Rv(i) + VT*log(I/Is + 1) - Vs;
    Iv(i) = myBisection(g,0,Vs/Rv(i),1e-9);
end
figure; plot(Rv,1000*Iv,'LineWidth',2); grid on
xlabel('R (\Omega)'); ylabel('I (mA)'); title('Effect of Resistance on Current')

% The current falls roughly like 1/R. The diode voltage stays near 0.6 V, so
% the resistor always sees about 4.4 V.

%% Function
function [root,n] = myBisection(f,xl,xu,tol)
% myBisection: root of f between xl and xu, to an absolute tolerance tol.
% n is the number of iterations used.

% Bisection only works if f has opposite signs at the two guesses.
assert(f(xl)*f(xu) < 0,'The guesses must bracket a root')
n = 0;
root = (xl + xu)/2;                     % First estimate: the midpoint
% The root is never farther from the midpoint than half the interval width,
% so stop once that distance is within the tolerance.
while (xu - xl)/2 > tol
    % Keep the half of the interval where f changes sign
    if f(xl)*f(root) < 0
        xu = root;
    else
        xl = root;
    end
    root = (xl + xu)/2;
    n = n + 1;
end
end

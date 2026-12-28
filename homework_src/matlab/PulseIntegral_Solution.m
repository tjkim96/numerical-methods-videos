%% Integral of a Pulse Train
% Problem: Write a signal with two rectangular pulses using unit steps, then find its running integral.
% Solution: Build S(t) and F(t) with heaviside() and plot them to check the hand sketches.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Signal
% heaviside(t-a) - heaviside(t-b) is a pulse equal to 1 for a < t < b and 0 elsewhere.
% Multiply each pulse by its height: 3 from t = 1 to 3, and -2 from t = 4 to 5.
% heaviside() requires the Symbolic Math Toolbox.
S = @(t) 3*(heaviside(t-1) - heaviside(t-3)) - 2*(heaviside(t-4) - heaviside(t-5));

%% Integral
% The integral of a unit step heaviside(t-a) is a ramp, (t-a)*heaviside(t-a),
% so integrate S one term at a time.
F = @(t) 3*(t-1).*heaviside(t-1) - 3*(t-3).*heaviside(t-3) ...
    - 2*(t-4).*heaviside(t-4) + 2*(t-5).*heaviside(t-5);

%% Plots
% F rises where S is positive, falls where S is negative, and is flat where S is zero.
subplot(2,1,1); fplot(S,[0 6],'LineWidth',2); grid on; ylabel('S(t)'); title('Pulse Train and Its Integral')
subplot(2,1,2); fplot(F,[0 6],'LineWidth',2); grid on; ylabel('F(t)'); xlabel('t (s)')

%% Check
% By areas: F(2) = 3*1 = 3, F(3.5) = 3*2 = 6, and F(6) = 6 - 2*1 = 4.
fprintf('F(2) = %g, F(3.5) = %g, F(6) = %g\n',F(2),F(3.5),F(6))

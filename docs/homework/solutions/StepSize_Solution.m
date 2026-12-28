%% Finite Difference Step Size
% Problem: Study how the step size h affects finite difference estimates of the derivative of exp(x)*sin(x).
% Solution: Compare forward, backward, and central differences with the exact derivative for h = 1 to 1e-14.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

f = @(x) exp(x).*sin(x);
x0 = 1;                                 % Point at which to find the derivative

%% a) Exact derivative
exact = exp(x0)*(sin(x0) + cos(x0));    % From the product rule

%% b) Finite differences
h = 10.^-(0:14);                        % Step sizes 1, 0.1, ..., 1e-14

% h is a vector, so each line computes all 15 estimates at once.
fwd = (f(x0+h) - f(x0))./h;             % Forward: uses the point ahead
bwd = (f(x0) - f(x0-h))./h;             % Backward: uses the point behind
cen = (f(x0+h) - f(x0-h))./(2*h);       % Central: uses both, 2h apart
pe = @(d) abs(d - exact)/abs(exact)*100;    % Percent error of an estimate d

%% c) Plot
loglog(h,pe(fwd),'o-',h,pe(bwd),'s-',h,pe(cen),'^-'); grid on
xlabel('h'); ylabel('Percent Error')
title('Effect of Step Size on Percent Error'); legend('Forward','Backward','Central','Location','north')

%% d) Best step sizes
% ~ ignores the smallest error itself and keeps only its index.
[~,i1] = min(pe(fwd)); [~,i2] = min(pe(bwd)); [~,i3] = min(pe(cen));
fprintf('Exact derivative: %.6f\n',exact)
% The exponents start at n = 0 but indices start at 1, so subtract 1.
fprintf('Best n: forward %d, backward %d, central %d\n',i1-1,i2-1,i3-1)

% Each curve is V-shaped because two errors compete:
%   Large h: truncation error dominates and shrinks with h. It is proportional to
%            h for forward/backward and to h^2 for central, so central is steeper.
%   Small h: roundoff error dominates and grows like 1/h. Subtracting two nearly
%            equal numbers loses digits, and dividing by a tiny h magnifies that loss.

%% Root Finding Table: Bisection
% Problem: Solve cos(x) = x with 3 iterations of the Bisection Method from two starting intervals.
% Solution: Rewrite the equation as f(x) = cos(x) - x = 0, plot it, and print the iteration tables.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

f = @(x) cos(x) - x;                    % The root of f is the solution of cos(x) = x

%% Graphs
% Figure 1: the solution is where the two curves cross (near x = 0.74).
figure; fplot(@(x) cos(x),[0 2]); hold on; fplot(@(x) x,[0 2]); grid on
xlabel('x'); ylabel('y'); title('Graphical Solution of cos(x) = x')
legend('cos(x)','x','Location','northwest')
% Figure 2: the same solution is where f(x) crosses zero.
figure; fplot(f,[0 2]); grid on; yline(0)
xlabel('x'); ylabel('f(x)'); title('f(x) = cos(x) - x')

%% Three bisection iterations for two starting intervals
xl_start = [0 0.5];                     % Lower guess for each interval
xu_start = [2 1];                       % Upper guess for each interval
for k = 1:length(xl_start)
    xl = xl_start(k);
    xu = xu_start(k);
    xr = NaN;                           % No root estimate yet, so the first ea prints as NaN
    fprintf('\nStarting interval [%g, %g]\n',xl,xu)
    for i = 1:3
        old = xr;                       % Save the previous estimate to compute ea
        xr = (xl + xu)/2;               % New estimate: the midpoint of the interval
        fprintf('%d  xl=%.4f xu=%.4f xr=%.4f f(xl)=%.4f f(xu)=%.4f f(xr)=%.4f ea=%.2f%%\n',...
            i,xl,xu,xr,f(xl),f(xu),f(xr),abs((xr-old)/xr)*100)
        % A negative product means f changes sign between xl and xr, so the root
        % is in the lower half. Otherwise, it is in the upper half.
        if f(xl)*f(xr) < 0
            xu = xr;
        else
            xl = xr;
        end
    end
end

%% Which Interval Does Better?
% [0.5, 1] is the better choice. It is four times narrower than [0, 2], so its
% largest possible error is four times smaller after the same number of iterations.
% Here, [0, 2] happens to land closer to the root (0.7391) after 3 iterations
% (0.75 vs. 0.6875), but that is luck: its midpoint fell near the root.

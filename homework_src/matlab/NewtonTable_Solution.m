%% Root Finding Table: Newton-Raphson
% Problem: Solve cos(x) = x with 3 iterations of the Newton-Raphson Method from x0 = 2 and x0 = -1.4.
% Solution: Apply x_new = x - f(x)/f'(x) to f(x) = cos(x) - x and print each iteration.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

f  = @(x) cos(x) - x;                   % The root of f solves cos(x) = x
df = @(x) -sin(x) - 1;                  % Derivative of f, found by hand

for x0 = [2 -1.4]                       % Repeat for each initial guess
    x = x0;
    fprintf('\nx0 = %g\n',x0)
    for i = 1:3
        % Follow the tangent line at x down to where it crosses zero
        xn = x - f(x)/df(x);
        fprintf('%d  x = %.6f  ea = %.4f%%\n',i,xn,abs((xn - x)/xn)*100)
        x = xn;                         % The new estimate becomes the next starting point
    end
end

%% Sketch of f(x) with the Tangent Line at x0 = -1.4
x0 = -1.4;
figure; fplot(f,[-10 120],'LineWidth',2); grid on; hold on
fplot(@(x) f(x0) + df(x0)*(x - x0),[-10 120],'r--')     % Tangent line at x0
plot(x0,f(x0),'ko','LineWidth',2)
yline(0); ylim([-10 5])                  % Zoom in to see where the tangent line crosses zero
xlabel('x'); ylabel('f(x)'); title('Newton-Raphson Step from x_0 = -1.4')
legend('f(x)','Tangent line at x_0','x_0','Location','southwest')

%% Analysis
% From x0 = 2, the method converges to 0.739085 in only 3 iterations.
% At x0 = -1.4 the slope -sin(x0) - 1 is nearly zero, so the first step
% jumps far from the root. The tangent line is almost flat and crosses zero
% near x = 106. The next two iterations do not recover.

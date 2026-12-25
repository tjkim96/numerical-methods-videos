%% Numerical Methods: Newton-Raphson Table (Solution)
clear; clc; close all

f  = @(x) cos(x) - x;
df = @(x) -sin(x) - 1;

for x0 = [2 -1.4]
    x = x0;
    fprintf('\nx0 = %g\n',x0)
    for i = 1:3
        xn = x - f(x)/df(x);
        fprintf('%d  x = %.6f  ea = %.4f%%\n',i,xn,abs((xn - x)/xn)*100)
        x = xn;
    end
end
% At x0 = -1.4 the slope -sin(x0) - 1 is nearly zero, so the first step
% jumps far from the root.

%% Numerical Methods: Finite Difference Step Size (Solution)
clear; clc; close all

f = @(x) exp(x).*sin(x);
x0 = 1;
exact = exp(x0)*(sin(x0) + cos(x0));

h = 10.^-(0:14);
fwd = (f(x0+h) - f(x0))./h;
bwd = (f(x0) - f(x0-h))./h;
cen = (f(x0+h) - f(x0-h))./(2*h);
pe = @(d) abs(d - exact)/abs(exact)*100;

loglog(h,pe(fwd),'o-',h,pe(bwd),'s-',h,pe(cen),'^-'); grid on
xlabel('h'); ylabel('Percent Error'); legend('Forward','Backward','Central','Location','north')

[~,i1] = min(pe(fwd)); [~,i2] = min(pe(bwd)); [~,i3] = min(pe(cen));
fprintf('Exact derivative: %.6f\n',exact)
fprintf('Best n: forward %d, backward %d, central %d\n',i1-1,i2-1,i3-1)

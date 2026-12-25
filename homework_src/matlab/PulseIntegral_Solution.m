%% Numerical Methods: Integral of a Pulse Train (Solution)
clear; clc; close all

S = @(t) 3*(heaviside(t-1) - heaviside(t-3)) - 2*(heaviside(t-4) - heaviside(t-5));
F = @(t) 3*(t-1).*heaviside(t-1) - 3*(t-3).*heaviside(t-3) ...
    - 2*(t-4).*heaviside(t-4) + 2*(t-5).*heaviside(t-5);

subplot(2,1,1); fplot(S,[0 6],'LineWidth',2); grid on; ylabel('S(t)')
subplot(2,1,2); fplot(F,[0 6],'LineWidth',2); grid on; ylabel('F(t)'); xlabel('t (s)')
fprintf('F(2) = %g, F(3.5) = %g, F(6) = %g\n',F(2),F(3.5),F(6))

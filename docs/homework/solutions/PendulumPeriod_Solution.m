%% Numerical Methods: Pendulum Periods (Solution)
clear; clc; close all

%% Parameters
L = (0.1:0.1:2)';                       % Lengths [m] (column)
g = [9.81 3.72 1.62];                   % Earth, Mars, Moon [m/s^2] (row)

%% a) Periods (no loops)
T = 2*pi*sqrt(L./g);                    % 20x3 matrix by implicit expansion
T_1m = T(abs(L - 1) < 1e-9,:);
fprintf('1 m pendulum: Earth %.3f s, Mars %.3f s, Moon %.3f s\n',T_1m)

%% b) Plot
plot(L,T,'o-','LineWidth',1.5)
grid on
xlabel('Length (m)'); ylabel('Period (s)')
title('Small-Angle Pendulum Period')
legend('Earth','Mars','Moon','Location','northwest')

%% c) Analysis
% The period grows with the square root of length and is longest where
% gravity is weakest.

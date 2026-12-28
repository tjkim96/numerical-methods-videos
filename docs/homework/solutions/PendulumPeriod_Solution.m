%% Pendulum Periods
% Problem: Find the small-angle period of pendulums from 0.1 to 2 m long on Earth, Mars, and the Moon.
% Solution: Divide a column of lengths by a row of gravities to get every combination without loops.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Parameters
L = (0.1:0.1:2)';                       % Lengths [m]; the ' makes a column (20x1)
g = [9.81 3.72 1.62];                   % Earth, Mars, Moon [m/s^2]; a row (1x3)

%% a) Periods (no loops)
% L is 20x1 and g is 1x3, so MATLAB expands both to 20x3 before dividing.
% Each row of T is one length and each column is one planet or moon.
T = 2*pi*sqrt(L./g);                    % 20x3 matrix by implicit expansion

% Find the row where L = 1 m. Values such as 0.1 are not stored exactly in
% binary, so compare with a small tolerance instead of using L == 1.
T_1m = T(abs(L - 1) < 1e-9,:);
fprintf('1 m pendulum: Earth %.3f s, Mars %.3f s, Moon %.3f s\n',T_1m)

%% b) Plot
% When T is a matrix, plot() draws one curve per column.
plot(L,T,'o-','LineWidth',1.5)
grid on
xlabel('Length (m)'); ylabel('Period (s)')
title('Small-Angle Pendulum Period')
legend('Earth','Mars','Moon','Location','northwest')

%% c) Analysis
% The period grows with the square root of length and is longest where
% gravity is weakest. For example, making the pendulum four times longer
% only doubles its period.

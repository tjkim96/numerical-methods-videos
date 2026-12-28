%% Motion of an Elevator
% Problem: Find the velocity and acceleration of an elevator from height measurements taken every 0.5 s.
% Solution: Write a finite difference function and apply it twice: height to velocity to acceleration.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

data = readmatrix('elevator.csv');
t = data(:,1);                          % Time [s]
y = data(:,2);                          % Height [m]

%% a) Velocity and b) Acceleration
v = finiteDiff(t,y);                    % Velocity is the derivative of height [m/s]
a = finiteDiff(t,v);                    % Acceleration is the derivative of velocity [m/s^2]
% Speed is the size of the velocity, so abs() covers motion in either direction.
[v_max,i] = max(abs(v));                % i is the index of the maximum speed
fprintf('Maximum speed %.3f m/s at t = %.1f s\n',v_max,t(i))
fprintf('Acceleration range: %.3f to %.3f m/s^2\n',min(a),max(a))

%% c) Plots
% subplot(3,1,k) selects the k-th of three stacked plots
subplot(3,1,1); plot(t,y); grid on; ylabel('y (m)'); title('Elevator Motion')
subplot(3,1,2); plot(t,v); grid on; ylabel('v (m/s)')
subplot(3,1,3); plot(t,a); grid on; ylabel('a (m/s^2)'); xlabel('t (s)')

%% d) Analysis
% The ride has three phases: the elevator speeds up for about 4 s, travels at a
% nearly constant 2 m/s, and slows to a stop over about the last 4 s.
% Differentiating amplifies measurement noise, so a is much rougher than y.
% Acceleration is differentiated twice, so the noise is amplified twice.

%% Function
function dydx = finiteDiff(x,y)
% finiteDiff: forward difference at the first point, backward at the last,
% and central at interior points.

dydx = zeros(size(y));                  % Preallocate (same size as y)
dydx(1) = (y(2) - y(1))/(x(2) - x(1));                      % Forward: no point before the first
dydx(end) = (y(end) - y(end-1))/(x(end) - x(end-1));        % Backward: no point after the last

% Central difference at every interior point without a loop. y(3:end) holds the
% neighbors on the right and y(1:end-2) holds the neighbors on the left.
dydx(2:end-1) = (y(3:end) - y(1:end-2))./(x(3:end) - x(1:end-2));
end

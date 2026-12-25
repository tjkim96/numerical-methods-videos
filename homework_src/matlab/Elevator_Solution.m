%% Numerical Methods: Elevator Motion (Solution)
clear; clc; close all

data = readmatrix('elevator.csv');
t = data(:,1); y = data(:,2);

v = finiteDiff(t,y);
a = finiteDiff(t,v);
[v_max,i] = max(v);
fprintf('Maximum speed %.3f m/s at t = %.1f s\n',v_max,t(i))
fprintf('Acceleration range: %.3f to %.3f m/s^2\n',min(a),max(a))

subplot(3,1,1); plot(t,y); grid on; ylabel('y (m)')
subplot(3,1,2); plot(t,v); grid on; ylabel('v (m/s)')
subplot(3,1,3); plot(t,a); grid on; ylabel('a (m/s^2)'); xlabel('t (s)')
% Differentiating amplifies measurement noise, so a is much rougher than y.

%% Function
function dydx = finiteDiff(x,y)
dydx = zeros(size(y));
dydx(1) = (y(2) - y(1))/(x(2) - x(1));
dydx(end) = (y(end) - y(end-1))/(x(end) - x(end-1));
dydx(2:end-1) = (y(3:end) - y(1:end-2))./(x(3:end) - x(1:end-2));
end

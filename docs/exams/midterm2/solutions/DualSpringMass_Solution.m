%% SAMPLE Midterm Exam 2 (Part 2), Problem 8: Dual Spring-Mass System
% Problem: Find the motion of two masses connected to a wall and to each other by springs.
% Solution: Rewrite the two second-order ODEs as four first-order ODEs and solve them with ode45().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all;

%% System Parameters
k = [5 5];                              % Stiffnesses [N/m]
m = [2 2];                              % Masses [kg]
w = [5 5];                              % Widths [m]
L = [2 2];                              % Spring lengths [m]
% Order: [x1; x2; v1; v2]. Mass 1 starts at 2 m, where spring 1 is unstretched. Mass 2 starts
% at 13 m, which stretches spring 2 by 4 m. Both masses start at rest.
IC = [L(1); L(1)+w(1)+L(2)+4; 0; 0];    % Initial conditions
dt = 0.01;                              % Step size
tmax = 20;                              % Maximum simulation time

%% a) Solve and b) Plot Displacements vs. Time
[t,y] = dualspringmass(k,m,w,L,IC,dt,tmax);
x1 = y(:,1);
x2 = y(:,2);
figure; plot(t,x1,t,x2,'--');
grid on
title('Displacements vs. Time');
xlabel('Time (s)'); ylabel('Displacements (m)');
legend('x_1(t)','x_2(t)')

%% Plotting Velocities vs. Time
% Columns 3 and 4 of y are the velocities
v1 = y(:,3);
v2 = y(:,4);
figure; plot(t,v1,t,v2,'--');
grid on
title('Velocities vs. Time');
xlabel('Time (s)'); ylabel('Velocities (m/s)');
legend('v_1(t)','v_2(t)')

%% Phase Plot
% Plot one position against the other. Time does not appear on either axis.
figure; plot(x1,x2);
grid on
xlabel('x_1 (m)'); ylabel('x_2 (m)');
title('Phase Plot')

%% Function
function [t,y] = dualspringmass(k,m,w,L,IC,dt,tmax)
% Coupled Spring-Mass System Numeric ODE Solver
%   Inputs:
%   k: Vector of stiffnesses. [k1 k2]
%   m: Vector of masses. [m1 m2]
%   w: Vector of block widths. [w1 w2]
%   L: Vector of spring lengths. [L1 L2]
%   IC: Vector of initial conditions. [x10 x20 v10 v20]
%   dt: Simulation time step size (scalar).
%   tmax: Maximum simulation time (scalar).
% 
%   Outputs:
%   t: Time vector.
%   y: Solution matrix. Columns are (in order) x1, x2, v1, v2.

% State vector: y(1) = x1, y(2) = x2, y(3) = v1, y(4) = v2
% Rows 1 and 2: the derivative of position is velocity.
% Rows 3 and 4: acceleration = (sum of spring forces)/mass, from the equations of motion.
% y(2)-y(1)-w(1)-L(2) is the stretch of spring 2, and y(1)-L(1) is the stretch of spring 1.
func = @(t,y) [y(3);
    y(4);
    (k(2)*(y(2)-y(1)-w(1)-L(2)) - k(1)*(y(1)-L(1)))/m(1);
    (-k(2)*(y(2)-y(1)-w(1)-L(2)))/m(2)];
[t,y] = ode45(func,0:dt:tmax,IC);
end

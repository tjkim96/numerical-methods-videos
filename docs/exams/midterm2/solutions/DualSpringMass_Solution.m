%% ME 2004: Dual Spring-Mass System (Solution)
clear; clc; close all;

%% System Parameters
k = [5 5];                              % Stiffnesses [N/m]
m = [2 2];                              % Masses [kg]
w = [5 5];                              % Widths [m]
L = [2 2];                              % Spring lengths [m]
IC = [L(1); L(1)+w(1)+L(2)+4; 0; 0];    % Initial conditions
dt = 0.01;                              % Step size
tmax = 20;                              % Maximum simulation time

%% Ploting Displacements vs. Time
[t,y] = dualspringmass(k,m,w,L,IC,dt,tmax);
x1 = y(:,1);
x2 = y(:,2);
figure; plot(t,x1,t,x2,'--');
grid on
title('Displacements vs. Time');
xlabel('Time (s)'); ylabel('Displacements (m)');
legend('x_1(t)','x_2(t)')

%% Plotting Velocities vs. Time
v1 = y(:,3);
v2 = y(:,4);
figure; plot(t,v1,t,v2,'--');
grid on
title('Velocities vs. Time');
xlabel('Time (s)'); ylabel('Velocities (m/s)');
legend('v_1(t)','v_2(t)')

%% Phase Plot
figure; plot(x1,x2);
grid on
xlabel('x_1(t)'); ylabel('x_2(t)');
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

func = @(t,y) [y(3);
    y(4);
    (k(2)*(y(2)-y(1)-w(1)-L(2)) - k(1)*(y(1)-L(1)))/m(1);
    (-k(2)*(y(2)-y(1)-w(1)-L(2)))/m(2)];
[t,y] = ode45(func,0:dt:tmax,IC);
end
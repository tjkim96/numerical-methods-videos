%% SAMPLE Midterm Exam 2 (Part 2), Problem 2: Raindrop Terminal Velocity
% Problem: Find the velocities of a small and a large raindrop, and when each nears its terminal velocity.
% Solution: Solve both first-order ODEs with ode45(), then use find() to locate 95% of terminal velocity.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% a) Solve ODE System
% System Parameters
g = 9.81;           % acceleration due to gravity (m/s^2)
c = 52.6;           % smaller raindrop constant (1/s)
a = 0.115;          % large raindrop constant (1/m)
vPercent = 0.95;    % percent of terminal velocity

% initial conditions
v0 = 0; % initial velocity of raindrops

% time increment
dt = 1e-4;

% smaller raindrop ODE
dvdt_small = @(t, v) g - c*v;

% larger raindrop ODE
dvdt_large = @(t, v) g - a*v.^2;

% define time span; guessed 10 seconds (play around with this!)
tspan = 0:dt:10;

% solve smaller raindrop with with ode45
[t,v_small] = ode45(dvdt_small, tspan, v0);

% solve larger raindrop with with ode45
[~,v_large] = ode45(dvdt_large, tspan, v0);

%% b) Plot
figure
% The velocities differ by a factor of about 50, so use a logarithmic y-axis
semilogy(tspan, v_small)
grid on; hold on
semilogy(tspan, v_large)
xlabel("t (s)")
ylabel("v (m/s)")
title("Raindrop Velocities")
legend("small", "large")

%% c) Terminal Velocity
% By 10 s, both velocities have leveled off, so the last value is the terminal velocity.
% Check: setting dv/dt = 0 gives v = g/c = 0.1865 m/s and v = sqrt(g/a) = 9.2360 m/s.
vSmall = v_small(end)   % smaller raindrop terminal velocity (m/s)
vLarge = v_large(end)   % larger raindrop terminal velocity (m/s)

%% d) Time to Terminal Velocity
% find(...,1) returns the first index at which the velocity reaches 95% of terminal.
% The velocity only increases, so it stays above 95% from then on.
% The small raindrop gets there about 30 times sooner.
idx = find(v_small >= vPercent*vSmall, 1);
tSmall = tspan(idx)     % time smaller raindrop attains 95% of terminal velocity (s)

idx = find(v_large >= vPercent*vLarge, 1);
tLarge = tspan(idx)     % time larger raindrop attains 95% of terminal velocity (s)

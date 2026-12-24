%% ME 2004: Raindrops (Solution)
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

%% Plot
figure
semilogy(tspan, v_small)
grid on; hold on
semilogy(tspan, v_large)
xlabel("t (s)")
ylabel("v (m/s)")
legend("small", "large")

%% Terminal Velocity
vSmall = v_small(end)   % smaller raindrop terminal velocity (m/s)
vLarge = v_large(end)   % larger raindrop terminal velocity (m/s)

%% Time to Terminal Velocity
idx = find(v_small >= vPercent*vSmall, 1);
tSmall = tspan(idx); % time smaller raindrop attains 95% of terminal velocity (s)

idx = find(v_large >= vPercent*vLarge, 1);
tLarge = tspan(idx); % time larger raindrop attains 95% of terminal velocity (s)

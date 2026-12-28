%% The Nonlinear Pendulum
% Problem: Compare the nonlinear pendulum with its small-angle (linear) model for 10 and 90 degree starts.
% Solution: Write each equation as two first-order ODEs, solve with ode45(), and measure the periods.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

L = 1;                                  % Length [m]
g = 9.81;                               % Gravity [m/s^2]
tspan = 0:0.001:10;                     % Small time step to locate the zero crossings [s]

%% a) First-Order Systems
% Let z(1) = theta and z(2) = d(theta)/dt. Then dz(1)/dt = z(2), and dz(2)/dt
% comes from the equation of motion. Angles must be in radians.
nonlin = @(t,z) [z(2); -(g/L)*sin(z(1))];
lin    = @(t,z) [z(2); -(g/L)*z(1)];        % sin(theta) replaced with theta
opts = odeset('RelTol',1e-8,'AbsTol',1e-8);

%% b) Solve, c) Plot, and d) Find the Periods
angles = [10 90];                       % Initial angles [deg]
for i = 1:2
    z0 = [deg2rad(angles(i)); 0];       % Initial angle [rad] and angular velocity [rad/s]
    [t,zn] = ode45(nonlin,tspan,z0,opts);
    [~,zl] = ode45(lin,tspan,z0,opts);

    % Column 1 of each solution is the angle. Convert it to degrees to plot.
    subplot(2,1,i)
    plot(t,rad2deg(zn(:,1)),t,rad2deg(zl(:,1)),'--'); grid on
    xlabel('t (s)'); ylabel('\theta (deg)'); legend('Nonlinear','Linear')
    title(['\theta_0 = ' num2str(angles(i)) ' deg'])

    % Period: time between successive downward zero crossings
    w = zn(:,1);
    % Compare each angle with the next one: positive now, zero or negative next.
    idx = find(w(1:end-1) > 0 & w(2:end) <= 0);
    % diff() gives the time between crossings and mean() averages them.
    % The linear period, 2*pi*sqrt(L/g), does not depend on the initial angle.
    fprintf('%d deg: nonlinear period %.3f s, linear %.3f s\n',...
        angles(i),mean(diff(t(idx))),2*pi*sqrt(L/g))
end

%% Analysis
% The linear model is acceptable for small angles. At 10 deg the periods differ
% by about 0.2%. At 90 deg the nonlinear period is about 18% longer, so the two
% solutions quickly drift apart.

%% A Draining Tank
% Problem: Find the water depth in a tank draining through a small outlet (Torricelli's law).
% Solution: Solve the ODE with ode45() at two tolerance settings and compare with the exact solution.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

A = 1.2;                                % Tank cross-section [m^2]
a = 0.002;                              % Outlet area [m^2]
g = 9.81;                               % Gravity [m/s^2]
h0 = 2;                                 % Initial depth [m]
k = (a/A)*sqrt(2*g);                    % Group the constants: dh/dt = -k*sqrt(h)

% ode45() requires a function of (t,h), even though t does not appear here.
% max(h,0) prevents the square root of a negative depth.
dhdt = @(t,h) -k*sqrt(max(h,0));

% Exact solution. max(...,0) keeps the depth at zero once the tank is empty.
exact = @(t) max(sqrt(h0) - k*t/2,0).^2;
tspan = 0:1:350;                        % Times at which to return the solution [s]

%% a) Default tolerances
[t,h1] = ode45(dhdt,tspan,h0);

%% c) Tighter tolerances
opts = odeset('RelTol',1e-8,'AbsTol',1e-8);
[~,h2] = ode45(dhdt,tspan,h0,opts);     % ~ skips the time output, which is the same as t

%% b) and c) Errors
% Tightening the tolerances cuts the largest error by a factor of about 10,000.
fprintf('Max error, default tolerances: %.2e m\n',max(abs(h1 - exact(t))))
fprintf('Max error, 1e-8 tolerances:    %.2e m\n',max(abs(h2 - exact(t))))

%% d) Draining time
% Set the exact solution equal to 0.10 m and solve for t by hand.
fprintf('Time to drain to 0.10 m: %.1f s\n',2*(sqrt(h0) - sqrt(0.1))/k)

%% b) Plot
plot(t,h1,'o',t,exact(t),'k-'); grid on
xlabel('t (s)'); ylabel('h (m)'); legend('ode45','Exact')
title('Depth of a Draining Tank')

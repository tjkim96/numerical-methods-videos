%% Numerical Methods: Draining Tank (Solution)
clear; clc; close all

A = 1.2; a = 0.002; g = 9.81; h0 = 2;
k = (a/A)*sqrt(2*g);
dhdt = @(t,h) -k*sqrt(max(h,0));
exact = @(t) max(sqrt(h0) - k*t/2,0).^2;
tspan = 0:1:350;

[t,h1] = ode45(dhdt,tspan,h0);
opts = odeset('RelTol',1e-8,'AbsTol',1e-8);
[~,h2] = ode45(dhdt,tspan,h0,opts);
fprintf('Max error, default tolerances: %.2e m\n',max(abs(h1 - exact(t))))
fprintf('Max error, 1e-8 tolerances:    %.2e m\n',max(abs(h2 - exact(t))))
fprintf('Time to drain to 0.10 m: %.1f s\n',2*(sqrt(h0) - sqrt(0.1))/k)

plot(t,h1,'o',t,exact(t),'k-'); grid on
xlabel('t (s)'); ylabel('h (m)'); legend('ode45','Exact')

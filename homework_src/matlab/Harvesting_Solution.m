%% Phase Portrait of a Harvested Population
% Problem: Find the fixed points of a harvested fish population and predict whether it survives.
% Solution: Plot dP/dt versus P, find its roots, and check the predictions with ode45().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

r = 0.8;                                % Growth rate [1/year]
K = 1000;                               % Carrying capacity [fish]
H = 150;                                % Harvest rate [fish/year]
f = @(P) r*P.*(1 - P/K) - H;            % Right-hand side of the ODE, dP/dt

%% Phase Portrait
% The population grows where the curve is above zero and shrinks where it is below.
figure; fplot(f,[0 1000],'LineWidth',2); grid on; yline(0)
xlabel('P'); ylabel('dP/dt'); title('Phase Portrait')

%% Fixed Points
% At a fixed point, dP/dt = 0. Expanding gives -(r/K)*P^2 + r*P - H = 0, and
% roots() takes the coefficients from the highest power to the lowest.
Pfix = sort(roots([-r/K r -H]));
% P = 250 is unstable: dP/dt changes from - to +, so P moves away from it.
% P = 750 is stable: dP/dt changes from + to -, so P moves toward it.
fprintf('Fixed points: %.1f (unstable) and %.1f (stable)\n',Pfix)

%% Solutions
figure; hold on; grid on
for P0 = [200 300 600 1000]             % Initial populations
    % Harvesting stops once the population is gone
    % (P > 0) is 0 when P reaches zero, which makes dP/dt = 0 from then on.
    [t,P] = ode45(@(t,P) f(P).*(P > 0),0:0.1:20,P0);
    plot(t,P,'LineWidth',1.5)
end
xlabel('t (years)'); ylabel('P'); ylim([0 1100])
% Starting at 200 (below 250), the population dies out. The others approach 750.

%% Largest Sustainable Harvest
% The growth term r*P*(1 - P/K) peaks at P = K/2 with the value r*K/4. If H is
% larger than this peak, dP/dt is always negative and the population dies out.
fprintf('Largest sustainable harvest: %.0f fish per year\n',r*K/4)

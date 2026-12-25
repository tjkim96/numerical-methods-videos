%% Numerical Methods: Harvested Fish Population (Solution)
clear; clc; close all

r = 0.8; K = 1000; H = 150;
f = @(P) r*P.*(1 - P/K) - H;

figure; fplot(f,[0 1000],'LineWidth',2); grid on; yline(0)
xlabel('P'); ylabel('dP/dt'); title('Phase Portrait')
Pfix = sort(roots([-r/K r -H]));
fprintf('Fixed points: %.1f (unstable) and %.1f (stable)\n',Pfix)

figure; hold on; grid on
for P0 = [200 300 600 1000]
    % Harvesting stops once the population is gone
    [t,P] = ode45(@(t,P) f(P).*(P > 0),0:0.1:20,P0);
    plot(t,P,'LineWidth',1.5)
end
xlabel('t (years)'); ylabel('P'); ylim([0 1100])
fprintf('Largest sustainable harvest: %.0f fish per year\n',r*K/4)

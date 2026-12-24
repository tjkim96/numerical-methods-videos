%% ME 2004: Brine Tanks (Solution)
clear; clc; close all

%% Parameters
r = 1;                  % Flowrate [L/s]
V = 1000;               % Liquid volume [L]
X0 = [20 100];          % Initial salt in each tank [g]
dt = 1;
t_end = 4e3;
t = 0:dt:t_end;

%% Solve
dXdt = @(t,X) [(r/V)*(X(2) - X(1));
    (r/V)*(X(1) - X(2))];
[~,X] = ode45(dXdt,t,X0);

% Plot
plot(t,X,'LineWidth',2)
grid on; hold on

xlabel("Time, t (s)",'fontsize',14,'Interpreter','latex')
ylabel("Salt in Tank, x (g)",'fontsize',14,'Interpreter','latex')
title("Brine Tanks",'fontsize',14,'Interpreter','latex')
set(gca,'TickLabelInterpreter','latex')
set(gcf,'Position',[940 238 881 714])   % Will probably need to change this on your computer

% Steady-State 
X_ss = mean(X0)
yline(X_ss,'k','LineWidth',1.5)
legend("$x_1$", "$x_2$","$x_{ss}$",'fontsize',14,'Interpreter','latex');


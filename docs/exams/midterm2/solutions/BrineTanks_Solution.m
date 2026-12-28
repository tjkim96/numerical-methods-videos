%% Midterm Exam 2 (Part 2), Problem 3: Brine Tanks
% Problem: Find the amount of salt over time in two tanks that pump brine into each other.
% Solution: Solve the two coupled ODEs with ode45() and find the steady state from conservation of salt.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Parameters
r = 1;                  % Flowrate [L/s]
V = 1000;               % Liquid volume [L]
X0 = [20 100];          % Initial salt in each tank [g]
dt = 1;                                 % Time step [s]
t_end = 4e3;                            % Long enough for both tanks to level off [s]
t = 0:dt:t_end;

%% a) Solve
% X(1) = salt in Tank 1 and X(2) = salt in Tank 2. Whatever leaves one tank enters the other,
% so the two rates are equal and opposite.
dXdt = @(t,X) [(r/V)*(X(2) - X(1));
    (r/V)*(X(1) - X(2))];
[~,X] = ode45(dXdt,t,X0);

%% c) Plot
plot(t,X,'LineWidth',2)
grid on; hold on

xlabel("Time, t (s)",'fontsize',14,'Interpreter','latex')
ylabel("Salt in Tank, x (g)",'fontsize',14,'Interpreter','latex')
title("Brine Tanks",'fontsize',14,'Interpreter','latex')
set(gca,'TickLabelInterpreter','latex')
set(gcf,'Position',[940 238 881 714])   % Will probably need to change this on your computer

%% b) Steady-State
% The system is closed, so the total salt never changes (20 + 100 = 120 g). The tanks have
% equal volumes and end up equally salty, so each one holds half: the average, 60 g.
X_ss = mean(X0)
yline(X_ss,'k','LineWidth',1.5)
legend("$x_1$", "$x_2$","$x_{ss}$",'fontsize',14,'Interpreter','latex');


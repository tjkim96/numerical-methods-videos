%% Midterm Exam 2 (Part 2), Problem 1: Newton's Law of Cooling
% Problem: Find the cooling constant k of a hot metal ball in water from temperature measurements.
% Solution: Estimate dT/dt with finite differences, then fit a line to dT/dt versus T - Ta. Its slope is -k.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all; 

%% Parameters
t = [0:5:25]';                          % Time [s]
T = [80 44.5 30 24.1 21.7 20.7]';       % Ball temperature [degC]
Ta = 20;                                % Water temperature [degC]

%% a) Derivative
% numericDerivatives.m must be in the same folder. It uses central differences in the middle
% of the data and forward/backward differences at the two ends.
dTdt = numericDerivatives(t,T);         % Compute dT/dt using the custom subfunction
%% b) Plots
% Temperature vs. time: the ball cools quickly at first, then levels off near Ta.
figure
plot(t,T,'o-','linewidth',1.5)
grid on
xlabel('Time (s)','fontsize',14,'Interpreter','latex')
ylabel('Ball Temperature $\left( ^\circ C \right)$','fontsize',14,'Interpreter','latex')
title('Ball Temperature vs. Time','fontsize',14,'Interpreter','latex')
set(gca,'TickLabelInterpreter','latex')

% dT/dt vs. time: always negative (cooling) and approaches zero as T approaches Ta.
figure
plot(t,dTdt,'o-','linewidth',1.5)
grid on
xlabel('Time (s)','fontsize',14,'Interpreter','latex')
ylabel('$\frac{dT}{dt} \ \left( \frac{^\circ C}{s} \right)$','fontsize',14,'Interpreter','latex')
title('Cooling Rate vs. Time','fontsize',14,'Interpreter','latex')
set(gca,'TickLabelInterpreter','latex')

%% c) Regression
% dT/dt = -k*(T - Ta) has the form y = m*x with x = T - Ta, y = dT/dt, and slope m = -k.
% numericDerivatives() returns a row vector, so transpose it because fit() requires columns.
[fo,gof] = fit((T-Ta),dTdt','poly1');   % Perform linear regression
coefs = coeffvalues(fo);                % Extract the coefficients of the best-fit lines
k = -coefs(1)                           % Display the k-value
R2 = gof.rsquare                        % Display the R^2 value

% Plot best-fit line
figure
plot(fo,(T-Ta),dTdt)
grid on

xlabel('Temperature Difference $\left( ^\circ C \right)$','fontsize',14,'Interpreter','latex')
ylabel('$\frac{dT}{dt} \ \left( \frac{^\circ C}{s} \right)$','fontsize',14,'Interpreter','latex')
title("Newton's Law of Cooling Experiment",'fontsize',14,'Interpreter','latex')
legend('fontsize',14,'Interpreter','latex')

set(gca,'TickLabelInterpreter','latex')
set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

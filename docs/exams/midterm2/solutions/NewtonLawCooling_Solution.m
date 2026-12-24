%% ME 2004: Newton's Law of Cooling (Solution)
% Description: This script calculates the "k" value for a Newton's Law of Cooling problem.
clear; clc; close all; 

%% Parameters
t = [0:5:25]';                          % Time [s]
T = [80 44.5 30 24.1 21.7 20.7]';       % Ball temperature [degC]
Ta = 20;                                % Water temperature [degC]

%% Derivative and Regression
dTdt = numericDerivatives(t,T);         % Compute dT/dt using the custom subfunction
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

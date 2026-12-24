%% ME 2004: Arlington Weather (Solution)
clear; clc; close all

%% a) Load/Plot Data
load('Arlington_Weather.mat')    

figure
plot(m,high,'ro','linewidth',2)
grid on; hold on
plot(m,low,'bs','linewidth',2)

xlabel('Month (ND)','fontsize',14,'Interpreter','latex')
ylabel('Average Temperature $\left( ^{\circ}F \right)$','fontsize',14,'Interpreter','latex')
title('2022 Arlington, VA Average Monthly High and Low','fontsize',14,'Interpreter','latex')
xlim([min(m) max(m)])

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

%% b) Derivative
dTHigh_dt = numericDerivatives(m,high);     % Get rate of change of high temps over time

figure
plot(m,dTHigh_dt,'ro','linewidth',2)
grid on; hold on

xlabel('Month (ND)','fontsize',14,'Interpreter','latex')
ylabel('Temperature Gradient $\left( ^{\circ}F \right)$','fontsize',14,'Interpreter','latex')
title('2022 Arlington, VA Average High Temp Rate of Change','fontsize',14,'Interpreter','latex')
xlim([min(m) max(m)])

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

%% c) Largest Change
[~,change] = max(abs(dTHigh_dt))        % output = 10 (aka, October)

%% d) Curve Fit
[fo,gof] = fit(m', low', 'poly2');
coefs = coeffvalues(fo)                 % These are in descending power order
R2 = gof.rsquare

%% SAMPLE Midterm Exam 2 (Part 2), Problem 4: Arlington Weather
% Problem: Analyze the 2022 average monthly high and low temperatures in Arlington, VA.
% Solution: Differentiate the highs with numericDerivatives() and fit a parabola to the lows with fit().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% a) Load/Plot Data
load('Arlington_Weather.mat')           % Loads m (month), high, and low

figure
plot(m,high,'ro','linewidth',2)
grid on; hold on
plot(m,low,'bs','linewidth',2)
legend('High','Low','fontsize',14,'Interpreter','latex')

xlabel('Month (ND)','fontsize',14,'Interpreter','latex')
ylabel('Average Temperature $\left( ^{\circ}F \right)$','fontsize',14,'Interpreter','latex')
title('2022 Arlington, VA Average Monthly High and Low','fontsize',14,'Interpreter','latex')
xlim([min(m) max(m)])

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

%% b) Derivative
% numericDerivatives.m must be in the same folder. It uses central differences in the middle
% of the data and forward/backward differences at the two ends.
dTHigh_dt = numericDerivatives(m,high);     % Get rate of change of high temps over time

figure
plot(m,dTHigh_dt,'ro','linewidth',2)
grid on; hold on

xlabel('Month (ND)','fontsize',14,'Interpreter','latex')
ylabel('Temperature Gradient $\left( ^{\circ}F/\mathrm{month} \right)$','fontsize',14,'Interpreter','latex')
title('2022 Arlington, VA Average High Temp Rate of Change','fontsize',14,'Interpreter','latex')
xlim([min(m) max(m)])

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

%% c) Largest Change
% abs() counts both increases and decreases. ~ ignores the maximum itself and keeps its index,
% which is the month number because the data start in month 1.
[~,change] = max(abs(dTHigh_dt))        % output = 10 (aka, October)

%% d) Curve Fit
% fit() requires column vectors, so transpose the row vectors with '. 'poly2' is a parabola.
[fo,gof] = fit(m', low', 'poly2');
coefs = coeffvalues(fo)                 % These are in descending power order
R2 = gof.rsquare                        % Fraction of the variation explained by the fit (1 is perfect)

%% Charging a Capacitor
% Problem: Find V0 and the time constant tau of a charging capacitor from measured voltages.
% Solution: Fit V = V0*(1 - exp(-t/tau)) directly, then compare with a linearized straight-line fit.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

load('CapacitorData.mat')               % Creates t [s] and V [V] in the workspace
t = t(:); V = V(:);                     % (:) forces column vectors, which fit() requires

%% a) Data
figure; plot(t,V,'bo'); grid on
xlabel('Time (s)'); ylabel('Voltage (V)'); title('Capacitor Voltage Data')

%% b) Nonlinear Fit
% Define the model. MATLAB treats every name except t as an unknown coefficient.
ft = fittype('V0*(1 - exp(-t/tau))','independent','t');

% Nonlinear fits search from an initial guess. StartPoint lists the coefficients
% in alphabetical order: V0 = 5 V, tau = 1 s.
[fo,gof] = fit(t,V,ft,'StartPoint',[5 1]);
fprintf('V0 = %.3f V, tau = %.3f s, R^2 = %.4f\n',fo.V0,fo.tau,gof.rsquare)
figure; plot(fo,t,V); grid on
xlabel('Time (s)'); ylabel('Voltage (V)'); title('Nonlinear Fit')
legend('Data','Fitted curve','Location','southeast')

%% c) Linearized fit using V0 = 9 V
% Rearranging the model gives log(1 - V/V0) = -t/tau (log is the natural log in MATLAB).
% This is a straight line with slope -1/tau.
keep = V < 8.5;                         % avoid log of values near zero
p = fit(t(keep),log(1 - V(keep)/9),'poly1');
fprintf('Linearized tau = %.3f s\n',-1/p.p1)     % p.p1 is the slope

% The two values of tau differ because the logarithm magnifies the noise in
% points near V0, and because V0 is assumed to be 9 V instead of being fitted.

%% d) Prediction
% Set V = 0.9*V0 in the model and solve for t. V0 cancels.
t90 = -fo.tau*log(1 - 0.9);
fprintf('Time to reach 90%% of V0: %.3f s\n',t90)

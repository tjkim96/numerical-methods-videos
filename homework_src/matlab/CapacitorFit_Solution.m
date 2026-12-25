%% Numerical Methods: Charging Capacitor (Solution)
clear; clc; close all

load('CapacitorData.mat')               % t [s], V [V]
t = t(:); V = V(:);

%% b) Nonlinear fit
ft = fittype('V0*(1 - exp(-t/tau))','independent','t');
[fo,gof] = fit(t,V,ft,'StartPoint',[5 1]);
fprintf('V0 = %.3f V, tau = %.3f s, R^2 = %.4f\n',fo.V0,fo.tau,gof.rsquare)
figure; plot(fo,t,V); grid on; xlabel('Time (s)'); ylabel('Voltage (V)')

%% c) Linearized fit using V0 = 9 V
keep = V < 8.5;                         % avoid log of values near zero
p = fit(t(keep),log(1 - V(keep)/9),'poly1');
fprintf('Linearized tau = %.3f s\n',-1/p.p1)

%% d) Prediction
t90 = -fo.tau*log(1 - 0.9);
fprintf('Time to reach 90%% of V0: %.3f s\n',t90)

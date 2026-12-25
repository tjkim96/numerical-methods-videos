%% Numerical Methods: River Discharge (Solution)
clear; clc; close all

x = [0 2 4 6 8 10 12 14 16 18 20];
H = [0 0.8 1.5 2.1 2.6 2.9 2.7 2.2 1.4 0.7 0];
U = [0 0.21 0.42 0.58 0.69 0.74 0.71 0.60 0.45 0.23 0];

A = trapz(x,H);  Q = trapz(x,H.*U);
fprintf('Area = %.2f m^2, discharge = %.3f m^3/s\n',A,Q)

k = 1:5:11;                             % x = 0, 10, 20 m
Q3 = trapz(x(k),H(k).*U(k));
fprintf('With 3 stations: %.3f m^3/s (%.1f%% error)\n',Q3,abs(Q3-Q)/Q*100)

Qc = cumtrapz(x,H.*U);
plot(x,Qc,'o-','LineWidth',2); grid on; hold on; yline(Q/2,'r--')
xlabel('x (m)'); ylabel('Cumulative Discharge (m^3/s)')
fprintf('Half of the flow lies within x = %.2f m of the bank\n',interp1(Qc,x,Q/2))

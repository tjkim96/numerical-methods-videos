%% River Discharge
% Problem: Find the cross-sectional area and discharge of a river from depth and velocity measurements.
% Solution: Integrate the data with trapz(), then use cumtrapz() to find where half of the flow occurs.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

x = [0 2 4 6 8 10 12 14 16 18 20];                          % Distance from the bank [m]
H = [0 0.8 1.5 2.1 2.6 2.9 2.7 2.2 1.4 0.7 0];              % Depth [m]
U = [0 0.21 0.42 0.58 0.69 0.74 0.71 0.60 0.45 0.23 0];     % Average velocity [m/s]

%% a) Area and discharge
A = trapz(x,H);                         % Area = integral of depth [m^2]
Q = trapz(x,H.*U);                      % Discharge = integral of depth*velocity [m^3/s]
fprintf('Area = %.2f m^2, discharge = %.3f m^3/s\n',A,Q)

%% b) Fewer measurements
k = 1:5:11;                             % Indices of x = 0, 10, 20 m
Q3 = trapz(x(k),H(k).*U(k));
% Percent error relative to the result with all 11 stations
fprintf('With 3 stations: %.3f m^3/s (%.1f%% error)\n',Q3,abs(Q3-Q)/Q*100)

%% c) Cumulative discharge
% trapz() returns one number. cumtrapz() returns the running total at every station.
Qc = cumtrapz(x,H.*U);
plot(x,Qc,'o-','LineWidth',2); grid on; hold on; yline(Q/2,'r--')
xlabel('x (m)'); ylabel('Cumulative Discharge (m^3/s)')
title('Cumulative Discharge Across the River')
legend('Cumulative discharge','Half of the total','Location','northwest')

% Swap the usual roles of x and y in interp1() to find the x where Qc = Q/2.
fprintf('Half of the flow lies within x = %.2f m of the bank\n',interp1(Qc,x,Q/2))

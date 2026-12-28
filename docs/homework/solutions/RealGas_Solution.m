%% Volume of a Real Gas
% Problem: Find the molar volume of CO2 at 350 K from the van der Waals equation, from 1 to 100 bar.
% Solution: Write the equation as a root finding problem and use fzero() with the ideal gas volume as the guess.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

R = 0.083145;                           % Gas constant [L bar/(mol K)]
a = 3.640;                              % CO2 attraction constant [L^2 bar/mol^2]
b = 0.04267;                            % CO2 molecular volume constant [L/mol]
T = 350;                                % Temperature [K]

% van der Waals equation with RT moved to the left, so the root is the molar volume v
vdw = @(v,P) (P + a./v.^2).*(v - b) - R*T;

%% a) One state
P = 40;                                 % Pressure [bar]
% fzero() needs a function of one variable. @(v) vdw(v,P) fixes P and leaves v unknown.
v = fzero(@(v) vdw(v,P),R*T/P);         % R*T/P is the ideal gas volume
fprintf('v = %.4f L/mol (ideal gas %.4f L/mol)\n',v,R*T/P)
fprintf('Percent difference at 40 bar: %.1f%%\n',abs(R*T/P - v)/v*100)

%% b) Sweep
Pv = 1:100;                             % Pressures [bar]
vv = zeros(size(Pv));                   % Preallocate the van der Waals volumes [L/mol]
for i = 1:length(Pv)
    vv(i) = fzero(@(v) vdw(v,Pv(i)),R*T/Pv(i));
end
vi = R*T./Pv;                           % Ideal gas volumes (no loop needed) [L/mol]

% The volume changes by a large factor, so use a logarithmic y-axis
semilogy(Pv,vv,Pv,vi,'--','LineWidth',1.5); grid on
xlabel('P (bar)'); ylabel('Molar Volume (L/mol)')
title('Molar Volume of CO_2 at 350 K'); legend('van der Waals','Ideal gas')

%% c) Analysis
pd = abs(vi - vv)./vv*100;              % Percent difference at every pressure
fprintf('Percent difference at 1 bar: %.1f%%, 15 bar: %.1f%%, 100 bar: %.1f%%\n',pd([1 15 100]))
fprintf('The difference is below 5%% up to %d bar\n',max(Pv(pd < 5)))
% The ideal gas law is acceptable at low pressure, where the molecules are far
% apart. The difference is 0.3% at 1 bar and stays under 5% up to about 16 bar,
% but it grows to 14% at 40 bar and 63% at 100 bar.

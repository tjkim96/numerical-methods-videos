%% Mixing Tanks
% Problem: Find the steady-state chemical concentrations in three connected, well-mixed tanks.
% Solution: Write one mass balance per tank as A*c = b, then use the matrix inverse and superposition.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% a) Mass Balances (by hand)
% Mass flow rate = flow rate * concentration, and inflow = outflow for each tank:
%   Tank 1: 6*ca + 2*c3 = 8*c1
%   Tank 2: 8*c1        = 9*c2          (the 1 m^3/s of clean water carries no mass)
%   Tank 3: 9*c2 + 2*cb = 11*c3         (outflow = 9 + 2)
% Move the unknowns to the left and the known inputs to the right.
A = [ 8  0 -2;                          % Tank 1
     -8  9  0;                          % Tank 2
      0 -9 11];                         % Tank 3
rhs = @(ca,cb) [6*ca; 0; 2*cb];         % Right-hand side for any inlet concentrations

%% b) Base case
% A does not depend on the inlet concentrations, so one inverse can be reused below.
Ai = inv(A);
c = Ai*rhs(10,25);                      % ca = 10, cb = 25 mg/m^3
fprintf('c1 = %.3f, c2 = %.3f, c3 = %.3f mg/m^3\n',c)

%% c) Parameter study
ca = 0:30;                              % Inlet concentrations to try [mg/m^3]
C = zeros(3,length(ca));                % One row per tank, one column per value of ca
for i = 1:length(ca), C(:,i) = Ai*rhs(ca(i),25); end
plot(ca,C,'LineWidth',2); grid on       % Draws one line per tank
xlabel('c_a (mg/m^3)'); ylabel('Concentration (mg/m^3)')
legend('c_1','c_2','c_3','Location','northwest')

% All three concentrations rise linearly with ca because the system is linear.
% They are not zero at ca = 0 because the cb stream still brings in chemical.

%% d) Superposition
% For a linear system, a CHANGE in the inputs gives a change in the outputs:
% dc = inv(A)*db. Here ca changes by -4 and cb changes by +10.
dc = Ai*[6*(-4); 0; 2*(10)];
fprintf('Changes: %.3f, %.3f, %.3f mg/m^3\n',dc)

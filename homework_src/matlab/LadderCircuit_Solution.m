%% A Resistor Network
% Problem: Find the three node voltages of a ladder circuit and study the effect of resistor R6.
% Solution: Write Kirchhoff's current law at each node as A*V = b and solve with the backslash operator.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

R = [100 220 150 330 180 270];          % Resistances R1 through R6 [ohm]
Vs = 12;                                % Source voltage [V]

%% a) Node Equations (by hand)
% The currents leaving each node sum to zero:
%   Node 1: (V1 - Vs)/R1 + V1/R2 + (V1 - V2)/R3 = 0
%   Node 2: (V2 - V1)/R3 + V2/R4 + (V2 - V3)/R5 = 0
%   Node 3: (V3 - V2)/R5 + V3/R6 = 0
% Collecting V1, V2, and V3 gives the matrix in the ladder() function below.

%% b) Base case
V = ladder(R,Vs);
fprintf('V1 = %.3f V, V2 = %.3f V, V3 = %.3f V\n',V)

%% c) Tests
% Each test is based on physics, not on a known answer.
assert(max(abs(ladder(R,0))) < 1e-12,'No source means no voltage')
assert(all(V > 0 & V < Vs),'Node voltages must lie between ground and the source')
% Doubling the source of a linear circuit doubles every voltage
assert(max(abs(ladder(R,2*Vs) - 2*V)) < 1e-9,'The circuit is linear')

%% d) Parameter study
R6 = 50:10:1000;                        % Values of R6 to try [ohm]
V3 = zeros(size(R6));                   % Preallocate
for i = 1:length(R6)
    Vi = ladder([R(1:5) R6(i)],Vs);     % Keep R1 through R5 and replace R6
    V3(i) = Vi(3);                      % Store only the third node voltage
end
plot(R6,V3,'LineWidth',2); grid on
xlabel('R_6 (\Omega)'); ylabel('V_3 (V)'); title('Effect of R_6 on V_3')

% V3 rises with R6 and then levels off. A larger R6 draws less current through
% R5, so less voltage is lost across R5 and V3 approaches V2.

%% Function
function V = ladder(R,Vs)
% ladder: node voltages V = [V1; V2; V3] for resistances R = [R1 ... R6] [ohm]
% and source voltage Vs [V].

G = 1./R;                               % Conductances [1/ohm]

% One row per node. Each diagonal entry is the sum of the conductances touching
% that node. Each off-diagonal entry is minus the conductance between two nodes.
A = [G(1)+G(2)+G(3), -G(3),           0;
     -G(3),          G(3)+G(4)+G(5), -G(5);
     0,              -G(5),           G(5)+G(6)];
b = [G(1)*Vs; 0; 0];                    % Only node 1 connects to the source
V = A\b;                                % Solve A*V = b
end

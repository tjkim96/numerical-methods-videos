%% Numerical Methods: Resistor Network (Solution)
clear; clc; close all

R = [100 220 150 330 180 270]; Vs = 12;

%% b) Base case
V = ladder(R,Vs);
fprintf('V1 = %.3f V, V2 = %.3f V, V3 = %.3f V\n',V)

%% c) Tests
assert(max(abs(ladder(R,0))) < 1e-12,'No source means no voltage')
assert(all(V > 0 & V < Vs),'Node voltages must lie between ground and the source')
assert(max(abs(ladder(R,2*Vs) - 2*V)) < 1e-9,'The circuit is linear')

%% d) Parameter study
R6 = 50:10:1000; V3 = zeros(size(R6));
for i = 1:length(R6)
    Vi = ladder([R(1:5) R6(i)],Vs);
    V3(i) = Vi(3);
end
plot(R6,V3,'LineWidth',2); grid on
xlabel('R_6 (\Omega)'); ylabel('V_3 (V)')

%% Function
function V = ladder(R,Vs)
G = 1./R;                               % Conductances
A = [G(1)+G(2)+G(3), -G(3),           0;
     -G(3),          G(3)+G(4)+G(5), -G(5);
     0,              -G(5),           G(5)+G(6)];
b = [G(1)*Vs; 0; 0];
V = A\b;
end

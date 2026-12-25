%% Numerical Methods: Simply Supported Beam (Solution)
clear; clc; close all

E = 200e9; I = 8e-6; L = 4; W = 5000;
x = 0:0.01:L;

%% Tests with assert()
y = simpleBeam(E,I,L,L/2,W,x);
assert(abs(y(1)) < 1e-12 && abs(y(end)) < 1e-12,'Supports must not move')
assert(abs(min(y) + W*L^3/(48*E*I)) < 1e-9,'Center load formula')
fprintf('Midspan deflection, load at center: %.3f mm\n',1000*min(y))

%% Parameter Study
figure; hold on; grid on
for a = 0.5:0.5:3.5
    y = simpleBeam(E,I,L,a,W,x);
    plot(x,1000*y,'LineWidth',1.5)
    plot(a,1000*simpleBeam(E,I,L,a,W,a),'kv','MarkerFaceColor','k')
end
xlabel('x (m)'); ylabel('Deflection (mm)'); title('Effect of Load Location')

%% Analysis
% The largest deflection occurs with the load at midspan. Doubling E or I
% halves the deflection, and doubling W doubles it.

%% Function
function y = simpleBeam(E,I,L,a,W,x)
b = L - a;
left  = -W*b*x.*(L^2 - b^2 - x.^2)/(6*L*E*I);
right = -W*a*(L - x).*(L^2 - a^2 - (L - x).^2)/(6*L*E*I);
y = left.*(x <= a) + right.*(x > a);
end

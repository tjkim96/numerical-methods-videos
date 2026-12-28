%% Simply Supported Beam with a Point Load
% Problem: Find the deflection of a simply supported beam and study the effect of the load location.
% Solution: Code the two-piece deflection formula as a function, test it with assert(), then loop over a.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

E = 200e9;                              % Young's modulus [Pa]
I = 8e-6;                               % Area moment of inertia [m^4]
L = 4;                                  % Beam length [m]
W = 5000;                               % Point load [N]
x = 0:0.01:L;                           % Positions along the beam [m]

%% Tests with assert()
% assert() does nothing if the condition is true and stops with the message if it is false.
y = simpleBeam(E,I,L,L/2,W,x);          % Load at midspan

% Test 1: the supports hold both ends in place. Compare with a tiny number
% instead of zero to allow for roundoff.
assert(abs(y(1)) < 1e-12 && abs(y(end)) < 1e-12,'Supports must not move')

% Test 2: a known result, y = -W*L^3/(48*E*I) at midspan for a center load.
assert(abs(min(y) + W*L^3/(48*E*I)) < 1e-9,'Center load formula')

% Downward is negative, so the largest deflection is the minimum of y.
fprintf('Midspan deflection, load at center: %.3f mm\n',1000*min(y))

%% Parameter Study
a_vec = 0.5:0.5:3.5;                    % Load locations [m]
y_peak = zeros(size(a_vec));            % Largest deflection for each load location [m]
figure; hold on; grid on                % hold on keeps all of the curves on one figure
for i = 1:length(a_vec)
    a = a_vec(i);
    y = simpleBeam(E,I,L,a,W,x);
    y_peak(i) = min(y);                 % Downward is negative, so the largest deflection is the minimum
    plot(x,1000*y,'LineWidth',1.5)      % Convert m to mm
    % Call the function at the single point x = a to place the load marker.
    % 'kv' = black downward-pointing triangle
    % HandleVisibility keeps the markers out of the legend
    plot(a,1000*simpleBeam(E,I,L,a,W,a),'kv','MarkerFaceColor','k','HandleVisibility','off')
end
xlabel('x (m)'); ylabel('Deflection (mm)'); title('Effect of Load Location')
legend([repmat('a = ',length(a_vec),1) num2str(a_vec','%.1f') repmat(' m',length(a_vec),1)],...
    'Location','southeastoutside')

%% Analysis
% Which load location gives the largest deflection?
[y_worst,i_worst] = min(y_peak);
fprintf('Largest deflection: %.3f mm with the load at a = %.1f m\n',1000*y_worst,a_vec(i_worst))

% Double one parameter at a time (load at midspan) and compare with the original deflection.
y0 = min(simpleBeam(E,I,L,L/2,W,x));
fprintf('Doubling E multiplies the deflection by %.2f\n',min(simpleBeam(2*E,I,L,L/2,W,x))/y0)
fprintf('Doubling I multiplies the deflection by %.2f\n',min(simpleBeam(E,2*I,L,L/2,W,x))/y0)
fprintf('Doubling W multiplies the deflection by %.2f\n',min(simpleBeam(E,I,L,L/2,2*W,x))/y0)

% The largest deflection occurs with the load at midspan. Doubling E or I
% halves the deflection, and doubling W doubles it.

%% Function
function y = simpleBeam(E,I,L,a,W,x)
% simpleBeam: deflection of a simply supported beam with a point load at x = a.
% Output y [m] is negative downward and has the same size as x.

b = L - a;                              % Distance from the load to the right end [m]

% Evaluate both formulas at every x. The .* and .^ allow x to be a vector.
left  = -W*b*x.*(L^2 - b^2 - x.^2)/(6*L*E*I);               % Valid for x <= a
right = -W*a*(L - x).*(L^2 - a^2 - (L - x).^2)/(6*L*E*I);   % Valid for x > a

% (x <= a) is 1 where true and 0 where false, so each formula is switched on
% only where it applies. This replaces a loop with an if statement.
y = left.*(x <= a) + right.*(x > a);
end

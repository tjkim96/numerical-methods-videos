%% A Tiered Electricity Bill
% Problem: Compute a monthly electricity bill whose price per kWh rises at 500 and 1000 kWh.
% Solution: Build the piecewise function with a loop, relational operators, and heaviside(), then compare.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

g = 0:1:1500;                           % Monthly energy use [kWh]

%% a) Loop
C1 = zeros(size(g));                    % Preallocate the bill [$]
for i = 1:length(g)
    if g(i) <= 500
        C1(i) = 12 + 0.11*g(i);             % $12 fee plus $0.11 per kWh
    elseif g(i) <= 1000
        C1(i) = 67 + 0.16*(g(i) - 500);     % $67 = bill at 500 kWh
    else
        C1(i) = 147 + 0.22*(g(i) - 1000);   % $147 = bill at 1000 kWh
    end
end

%% b) Vectorized
% Start with the first rate everywhere, then add only the INCREASE in rate above each limit:
%   0.16 - 0.11 = 0.05 above 500 kWh, and 0.22 - 0.16 = 0.06 above 1000 kWh.
% (g > 500) is 1 where true and 0 where false, so it switches the extra cost on.
C2 = 12 + 0.11*g + 0.05*(g - 500).*(g > 500) + 0.06*(g - 1000).*(g > 1000);

%% c) heaviside()
% heaviside(g - 500) is a unit step that turns on at g = 500, like (g > 500) above.
% It equals 0.5 exactly at the step, but (g - 500) is zero there, so it does not matter.
% heaviside() requires the Symbolic Math Toolbox.
C3 = 12 + 0.11*g + 0.05*(g - 500).*heaviside(g - 500) ...
    + 0.06*(g - 1000).*heaviside(g - 1000);

%% d) Plot
% Different line styles keep all three curves visible even though they overlap.
plot(g,C1,'k-',g,C2,'r--',g,C3,'b:','LineWidth',2); grid on
xlabel('Energy Use (kWh)'); ylabel('Monthly Bill ($)')
title('Tiered Electricity Bill')
legend('Loop','Vectorized','heaviside','Location','northwest')

%% e) Analysis
% The curves overlap. The largest difference is below a tiny tolerance, which allows for roundoff.
assert(max(abs(C1 - C2)) < 1e-9 && max(abs(C1 - C3)) < 1e-9)

% g == 320 is true at one element, so C1(g == 320) is the bill for 320 kWh.
bills = [C1(g == 320) C1(g == 750) C1(g == 1240)];
fprintf('Bills for 320, 750, 1240 kWh: $%.2f, $%.2f, $%.2f\n',bills)

%% SAMPLE Midterm Exam 1 (Part 2), Problem 2: Mass-Spring System
% Problem: Find the displacements of three hanging masses connected by five springs, and study the effect of W3.
% Solution: Write the force balances as A*x = b, solve with backslash inside a function, then sweep W3.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all; 

%% c) Function Call
% Parameters
k = [1 2 1 1 2];    % k = [k1 k2 k3 k4 k5]
W = [1 2 1];        % W = [W1 W2 W3]
x = ms(k,W)
% All of the displacements are positive (downward), as expected for hanging weights.

%% d) Parameter Study 
W3_vec = 10:0.1:20;                     % Values of W3 to try [N]
x_vec = zeros(length(x),length(W3_vec));    % One row per mass, one column per W3 value

for i=1:length(W3_vec)
    % Keep W1 = 1 N and W2 = 2 N, and change only W3
    x_vec(:,i) = ms(k,[1 2 W3_vec(i)]);
end

figure
% Each row of x_vec becomes one line
plot(W3_vec,x_vec,'.-')
grid on; hold on

xlabel('W_3 (N)')
ylabel('Mass Displacements (m)')
title('Effect of W3 on the Mass Displacements')
legend('x_1','x_2','x_3','Location','northwest')

%% e) Max W3
x2_max = 9;                             % Largest allowable x2 [m]
yline(x2_max,'k--','x_2 limit','HandleVisibility','off')    % Keep this line out of the legend
% x_vec(2,:) <= x2_max is true wherever x2 is acceptable. Use it to keep only the
% acceptable W3 values, then take the largest one.
W3_max = max(W3_vec(x_vec(2,:) <= x2_max))

% The precision of this "graphical method" depends on the step size of W3_vec. 
% Decreasing the step size yields a more precise answer. 
% You could alternatively solve this via the matrix inverse.
% Think about it this way: when W3 = 1 N, x2 = 2.733 m.
% How much does W3 need to increase (from 1 N) to make x2 go from 2.733 to 9? 
% (x2_max-2.733) = AInv(2,3)*(W3_max - 1) --> solve for W3_max
% The matrix inverse gives the analytical answer. You will find that the "graphical method"
% converges to the analytical answer as the step size of W3_vec decreases. 
% Here, the graphical method gives 12.7 N and the analytical answer is 12.75 N.

%% f) Analysis
% 1) No displacements are 0. This makes sense because W3 is nonzero and pulls on all of the masses.
% 2) No displacements are negative. This makes sense because each W is positive (downwards is taken
% as +x).
% 3) The lines do not intersect in this W3 range. This makes sense because pulling down on m3 also
% forces m1 and m2 down. m3 moves the most and m1 the least, so the lines spread apart.
% (But if you play around with W3_vec, something interesting happens...)

%% b) Function
function x = ms(k,W)
% ms: solves a mass-spring system.
% 
% Inputs:
%   k:          Spring stiffnesses [N/m] (row vector)
%   W:          Weights [N] (row vector)
% 
% Outputs:
%   x:          Displacements [m] (column vector)


% The equations are (rearranged in order):
%   (k1+k2+k3+k5)*x1 + (-k3)*x2     + (-k5)*x3    = W1
%           (-k3)*x1 + (k3+k4)*x2   + (-k4)*x3    = W2
%           (-k5)*x1 + (-k4)*x2     + (k4+k5)*x3  = W3
% 
% Therefore:
% A = [k1+k2+k3+k5  -k3     -k5
%      -k3          k3+k4   -k4
%      -k5          -k4     k4+k5];
% b = [W1 W2 W3]';
A = [k(1)+k(2)+k(3)+k(5)  -k(3)     -k(5)
     -k(3)          k(3)+k(4)   -k(4)
     -k(5)          -k(4)     k(4)+k(5)];
b = W';                                 % Transpose the row vector into a column

x = A\b;                                % Solve A*x = b
end

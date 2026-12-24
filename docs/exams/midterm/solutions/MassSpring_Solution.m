%% ME 2004: Mass-Spring System (Solution)
clear; clc; close all; 

%% c) Function Call
% Parameters
k = [1 2 1 1 2];    % k = [k1 k2 k3 k4 k5]
W = [1 2 1];        % W = [W1 W2 W3]
x = ms(k,W)

%% d) Parameter Study 
W3_vec = 10:0.1:20;
x_vec = zeros(length(x),length(W3_vec));

for i=1:length(W3_vec)
    x_vec(:,i) = ms(k,[1 2 W3_vec(i)]);
end

figure
plot(W3_vec,x_vec,'.-')
grid on; hold on

xlabel('W_3 (N)')
ylabel('Mass Displacements (m)')
title('Effect of W3 on the Mass Displacements')
legend('x_1','x_2','x_3','Location','northwest')

%% e) Max W1
x2_max = 9;
yline(x2_max)
W3_max = max(W3_vec(x_vec(2,:) <= x2_max))

% The precision of this "graphical method" depends on the step size of W3_vec. 
% Decreasing the step size yields a more precise answer. 
% You could alternatively solve this via the matrix inverse.
% Think about it this way: when W3 = 1 N, x2 = 2.733 m.
% How much does W3 need to increase (from 1 N) to make x2 go from 2.733 to 9? 
% (x2_max-2.733) = AInv(2,3)*(W3_max - 1) --> solve for W3_max
% The matrix inverse gives the analytical answer. You will find that the "graphical method"
% converges to the analytical answer as the step size of W3_vec decreases. 

%% f) Analysis
% 1) No displacements are 0. This makes sense because W3 is nonzero and pulls on all of the masses.
% 2) No displacements are negative. This makes sense because each W is positive (downwards is taken
% as +x).
% 3) The lines are parallel. This makes sense because pulling down on m3 also forces m1 and m2 down,
% so no masses will ever intersect in this W3 range. (But if you play around with W3_vec, something 
% interesting happens...) 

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
%           (-k5)*x1 + (-k4)*x2     + (k4+k5)*x3  = W2
% 
% Therefore:
% A = [k1+k2+k3+k5  -k3     -k5
%      -k3          k3+k4   -k4
%      -k5          -k4     k4+k5];
% b = [W1 W2 W3]';
A = [k(1)+k(2)+k(3)+k(5)  -k(3)     -k(5)
     -k(3)          k(3)+k(4)   -k(4)
     -k(5)          -k(4)     k(4)+k(5)];
b = W';

x = A\b;
end

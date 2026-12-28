%% Midterm Exam 1 (Part 2), Problem 2: Equation of a Plane
% Problem: Find the coefficients of the plane c1*x + c2*y + c3 = z that passes through three points.
% Solution: Write one equation per point as A*c = b, solve with the matrix inverse, and reuse it for part (e).
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all; 

%% c) Test Cases
% In this section, write at least 1 test case using assert()

% Both cases use horizontal planes (z = constant), where c1 = c2 = 0 and c3 is the height.
testcase = 2;                       % Change this to 1 or 2
switch testcase
    case 1
        % Test a plane parallel to the xy plane with a height of 0
        x_test = [1 -1 3]';         % Can be anything
        y_test = [2 0 10]';         % Can be anything
        z_test = zeros(3,1);        % Must be the zero vector
        c_expected = zeros(3,1);    % Coefs of this plane should all be 0 (why? I'll leave that to you!)

    case 2
        % Test a plane parallel to the xy plane with a height of 5
        x_test = [1 -1 4]';         % Can be anything
        y_test = [2 4 10]';         % Can be anything
        z_test = 5*ones(3,1);       
        c_expected = [0 0 5]';
end

% ~ ignores the second output (the inverse), which is not needed for the test
[c_test,~] = plane(x_test,y_test,z_test);
% all() requires every coefficient to be within the tolerance
assert(all(abs(c_test - c_expected) < 0.001),'Incorrect c-values')
fprintf('Test case %d passed! \n',testcase)

%% d) Call Function
% In this section, determine each c-value given the following points:
x = [3.3 -0.1 3.9]';        % x = [x1 x2 x3]
y = [1.9 -3.5 1.5]';        % y = [y1 y2 y3]
z = [-2 4.5 2.5]';          % z = [z1 z2 z3]
[c,AInv] = plane(x,y,z)

%% e) New Coefficient Value
% In this section, determine the new c1 value without re-solving the system.
% c = AInv*b, so AInv(1,3) is the change in c1 per unit change in z3 (the third entry of b).
% Therefore, del_c1 = AInv(1,3)*del_z3. Rearrange to solve for del_z3.
c_new = 3.5;                            % Desired value of c1
del_c1 = c_new-c(1);                    % Required change in c1
del_z3 = del_c1/AInv(1,3)

AInv*[-2 4.5 2.5+del_z3]'   % Check that c1=3.5 after computing AInv*(new b vector)

%% b) Function
function [c,AInv] = plane(x,y,z)
% plane: uses the matrix inverse to determine the coefficients governing a plane given 3 points 
% lying on the plane.
% 
% Inputs:
%   x:      x-coordinates of the 3 points; i.e., x=[x1 x2 x3] (column vector)
%   y:      y-coordinates of the 3 points; i.e., y=[y1 y2 y3] (column vector)    
%   z:      z-coordinates of the 3 points; i.e., z=[z1 z2 z3] (column vector)
% 
% Outputs:
%   c:      coefficients of the plane; i.e., c=[c1 c2 c3] (column vector)
%   AInv:   inverse "A" matrix 
% 
% Write your code below:



% The equations are:
%   c1*x1 + c2*y1 + c3 = z1
%   c1*x2 + c2*y2 + c3 = z2
%   c1*x3 + c2*y3 + c3 = z3
% 
% Therefore:
% A = [x1 y1 1
%      x2 y2 1
%      x3 y3 1]
% c = [c1 c2 c3]'
% b = [z1 z2 z3]'
A = [x y ones(length(x),1)];            % The column of ones multiplies c3
AInv = inv(A);                          % The problem asks for the matrix inverse
c = AInv*z;                             % The z-coordinates are the right-hand side, b


% Plot (not required, but cool!)
points = [x';                           % One row per coordinate, one column per point
    y';
    z'];

figure
plot3(x(1),y(1),z(1),'bo','linewidth',2)
grid on; hold on
plot3(x(2),y(2),z(2),'bo','linewidth',2)
plot3(x(3),y(3),z(3),'bo','linewidth',2)
fill3(points(1,:),points(2,:),points(3,:),'r')    % Shade the triangle between the three points
alpha(0.3)      % Change plane's transparency

xlabel('x','fontsize',14,'Interpreter','latex')
ylabel('y','fontsize',14,'Interpreter','latex')
zlabel('z','fontsize',14,'Interpreter','latex')
title('3D Plane','fontsize',14,'Interpreter','latex')
legend('','','Individual Points','Plane',...
    'location','northwest','fontsize',14,'Interpreter','latex')

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer
end

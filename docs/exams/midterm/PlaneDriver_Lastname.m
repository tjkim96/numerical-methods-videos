%% ME 2004: Equation of a Plane
% NAME: ________________  (also please rename this file)
% Description: This file determines the coefficients of a plane spanning 3 points. 
clear; clc; close all; 

%% c) Test Cases
% In this section, write at least 1 test case using assert()


%% d) Call Function
% In this section, determine each c-value given the following points:
x = [3.3 -0.1 3.9]';        % x = [x1 x2 x3]
y = [1.9 -3.5 1.5]';        % y = [y1 y2 y3]
z = [-2 4.5 2.5]';          % z = [z1 z2 z3]


%% e) New Coefficient Value
% In this section, determine the new c1 value without re-solving the system.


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




end

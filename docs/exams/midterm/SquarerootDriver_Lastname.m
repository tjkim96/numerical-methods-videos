%% ME 2004: "Divide and Average"
% NAME: ________________  (also please rename this file)
clear; clc; close all

%% c) Test Case
% In this section, write at least 1 test case using assert()
format long         % Prints more decimal places. Type "format" into the Command Window to revert.


%% d) Function Calls
% 1) a=2, tol=1e-3


% 2) a=2, tol=1e-6


% 3) a=25, tol=1e-3


% 4) a=25, tol=1e-6


%% e) Tolerance Parameter Study



% xlabel('Desired Tolerance (ND)')
% ylabel('Square Root Estimate (ND)')
% title('Effect of Tolerance on the Divide-and-Average Method Results')


%% b) Function
function [x,err] = squareroot(a,tol)
% squareroot: calculates the square root of a positive number via the "divide and average" method.
% 
% Inputs:
%   a:              Number to calculate the square root of [ND] (scalar)
%   tol:            Stopping tolerance [ND] (scalar)
% 
% Output:
%   x:              Approximated square root of a [ND] (scalar)
%   err:            The corresponding error [ND] (scalar)




end

%% SAMPLE Midterm Exam 1 (Part 2), Problem 1: "Divide and Average" Square Root
% Problem: Approximate the square root of a positive number with the iterative "divide and average" method.
% Solution: Repeat the update in a while loop until the error is below a tolerance, then study the tolerance.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% c) Test Case
% In this section, write at least 1 test case using assert()
format long         % Prints more decimal places. Type "format" into the Command Window to revert.

% The square root of 4 is 2...right...?
% The last digits may be off, so test with a tolerance instead of using x_test == x_expected.
% err_test is exactly 0 here because the first guess, a/2 = 2, is already the answer.
[x_test,err_test] = squareroot(4,1e-3)
x_expected = 2;
assert(abs(x_test - x_expected) < 1e-3,'sqrt(4) should be around 2')
fprintf('All tests completed! \n')

%% d) Function Calls
% The semicolons are left off so that x and err print to the Command Window.
% Each pass roughly doubles the number of correct digits, so the final error is
% often far smaller than the tolerance.
% 1) a=2, tol=1e-3
[x,err] = squareroot(2,1e-3)

% 2) a=2, tol=1e-6
[x,err] = squareroot(2,1e-6)

% 3) a=25, tol=1e-3
[x,err] = squareroot(25,1e-3)

% 4) a=25, tol=1e-6
[x,err] = squareroot(25,1e-6)

%% e) Tolerance Parameter Study
a = 50;
tol_vec = 10.^([-6:-1]);    % Vector of tolerances 
err_vec = 0*tol_vec;        % Actually not needed for this part, but it's here for completeness
x_vec = 0*tol_vec;

% Call the function once per tolerance and store each result
for i=1:length(err_vec)
    [x_vec(i),err_vec(i)] = squareroot(a,tol_vec(i));
end

figure
% The tolerances span several powers of 10, so use a logarithmic x-axis
semilogx(tol_vec,x_vec,'bd--','LineWidth',2)    % Play around with the plot type!
grid on

xlabel('Desired Tolerance (ND)')
ylabel('Square Root Estimate (ND)')
title('Effect of Tolerance on the Divide-and-Average Method Results')

% Analysis
% The function performs pretty well at all tolerances (the x_vec data points nearly form a
% horizontal line), so there are marginal gains to be had by supplying a tighter tolerance. 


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

x_old = a/2;        % Set x_old for the first iteration
err = inf;          % Set err for the first iteration (this is a dummy value so the loop executes)

% A while loop is used because the number of iterations is not known in advance
while err >= tol
    x_new = (x_old + a/x_old)/2;        % Update x_new
    err = abs((x_new-x_old)/x_new);     % Update error
    x_old = x_new;                      % Update x_old (x_old in next iteration = x_new this iteration)
end
% The loop has ended, so the latest estimate is the answer
x = x_new;
end

%% Matrix Dimensions and Operations
% Problem: Find the sizes of three matrices, compute four products, and spot the illegal operations.
% Solution: Check the hand calculations with size(), matrix products (*), and element-wise products (.*).
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Define the Matrices
% Spaces separate columns and semicolons separate rows.
A = [2 -1; 0 4; 3 5];
B = [1; -2];
C = [6 0 -3; 1 2 2];

%% Dimensions
% size() returns [rows columns]. The semicolons are left off so the results print.
size(A), size(B), size(C)

%% Legal Operations
% Matrix multiplication (*) needs matching inner dimensions: (m x n)*(n x p) = (m x p).
% Element-wise multiplication (.*) needs two matrices of the same size.
D = A*B                 % (3x2)*(2x1) = 3x1
E = A'.*C               % A' is 2x3, the same size as C, so the result is 2x3
F = C*A                 % (2x3)*(3x2) = 2x2
G = B'*C                % (1x2)*(2x3) = 1x3

%% Illegal Operations
% Each of these would stop the script with an error:
%   A + C    the sizes differ (3x2 vs 2x3)
%   B*A      the inner dimensions differ (1 vs 3)
%   A*C'     the inner dimensions differ (2 vs 3)

%% Numerical Methods: Matrix Dimensions and Operations (Solution)
clear; clc; close all

A = [2 -1; 0 4; 3 5];
B = [1; -2];
C = [6 0 -3; 1 2 2];

size(A), size(B), size(C)
D = A*B                 % (3x2)*(2x1) = 3x1
E = A'.*C               % element-wise product of two 2x3 matrices
F = C*A                 % (2x3)*(3x2) = 2x2
G = B'*C                % (1x2)*(2x3) = 1x3
% Illegal: A + C (3x2 vs 2x3), B*A (inner dimensions 1 and 3 differ),
% and A*C' (inner dimensions 2 and 3 differ).

%% Existence and Uniqueness
% Problem: Decide whether four linear systems Ax = b have no solution, one solution, or infinitely many.
% Solution: Compare rank(A), rank([A b]), and the number of unknowns, then solve with backslash or rref().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Define the Systems
% A cell array can hold matrices of different sizes. Each row is one case: {A, b}.
cases = {[2 1; 4 2], [3; 6]; ...                    % Case a
         [2 1; 4 2], [3; 5]; ...                    % Case b
         [1 -1; 2 3], [1; 12]; ...                  % Case c
         [1 2 1; 0 1 -1; 1 3 0], [4; 1; 5]};        % Case d

%% Classify and Solve Each System
for i = 1:size(cases,1)                 % size(...,1) = number of rows = number of cases
    A = cases{i,1};                     % Curly braces pull out the contents of a cell
    b = cases{i,2};
    r = rank(A);                        % Number of independent equations
    ra = rank([A b]);                   % Rank of the augmented matrix
    % 'a'+i-1 gives the character code of a, b, c, d, which %c prints as a letter
    fprintf('Case %c: rank(A) = %d, rank([A b]) = %d, unknowns = %d\n','a'+i-1,r,ra,size(A,2))
    if r < ra
        % b adds a new direction that the columns of A cannot reach
        disp('  No solution')
    elseif r < size(A,2)
        % Consistent, but there are fewer independent equations than unknowns
        disp('  Infinitely many solutions. rref([A b]):'), disp(rref([A b]))
    else
        % Consistent with full rank: exactly one solution
        x = A\b
    end
end

%% Reading the rref() Results
% Case a: x1 = 1.5 - 0.5*x2, where x2 can be any number.
% Case d: x1 = 2 - 3*x3 and x2 = 1 + x3, where x3 can be any number.

%% Existence and Uniqueness
% Problem: Decide whether four linear systems Ax = b have no solution, one solution, or infinitely many.
% Solution: Compare rank(A), rank([A b]), and the number of unknowns, then solve with backslash or rref().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Classify and Solve Each System
% The function at the end of the script does the same steps for every case.
disp('Case a:'), classify([2 1; 4 2],[3; 6])
disp('Case b:'), classify([2 1; 4 2],[3; 5])
disp('Case c:'), classify([1 -1; 2 3],[1; 12])
disp('Case d:'), classify([1 2 1; 0 1 -1; 1 3 0],[4; 1; 5])

%% Reading the rref() Results
% Case a: x1 = 1.5 - 0.5*x2, where x2 can be any number.
% Case d: x1 = 2 - 3*x3 and x2 = 1 + x3, where x3 can be any number.

%% Function
function classify(A,b)
% classify: prints whether A*x = b has no solution, one solution, or infinitely
% many solutions, along with the solution(s).

rank_A = rank(A);                       % Number of independent equations
rank_Ab = rank([A b]);                  % Rank of the augmented matrix
[~,n] = size(A);                        % Number of columns = number of unknowns
fprintf('  rank(A) = %d, rank([A b]) = %d, unknowns = %d\n',rank_A,rank_Ab,n)

if rank_A ~= rank_Ab
    % Inconsistent: b points in a direction that the columns of A cannot reach
    disp('  No solution')
elseif rank_A < n
    % Consistent, but there are fewer independent equations than unknowns
    disp('  Infinitely many solutions. rref([A b]):')
    disp(rref([A b]))
else
    % Consistent with full rank: exactly one solution
    disp('  One solution. x = A\b:')
    disp(A\b)
end
end

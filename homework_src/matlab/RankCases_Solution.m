%% Numerical Methods: Existence and Uniqueness (Solution)
clear; clc; close all

cases = {[2 1; 4 2], [3; 6]; ...
         [2 1; 4 2], [3; 5]; ...
         [1 -1; 2 3], [1; 12]; ...
         [1 2 1; 0 1 -1; 1 3 0], [4; 1; 5]};

for i = 1:size(cases,1)
    A = cases{i,1}; b = cases{i,2};
    r = rank(A); ra = rank([A b]);
    fprintf('Case %c: rank(A) = %d, rank([A b]) = %d, unknowns = %d\n','a'+i-1,r,ra,size(A,2))
    if r < ra
        disp('  No solution')
    elseif r < size(A,2)
        disp('  Infinitely many solutions. rref([A b]):'), disp(rref([A b]))
    else
        x = A\b
    end
end

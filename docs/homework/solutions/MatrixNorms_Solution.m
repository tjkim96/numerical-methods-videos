%% Numerical Methods: Matrix Norms (Solution)
clear; clc; close all

for b = [-3:-1 1:6]
    A = [1 2; b 3];
    fprintf('b = %2d: ||A||_1 = %g, ||A||_inf = %g\n',b,norm(A,1),norm(A,inf))
end
% ||A||_1 > ||A||_inf only for b = -1 and b = 1.

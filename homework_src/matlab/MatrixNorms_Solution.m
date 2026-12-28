%% Matrix Norms
% Problem: Find the nonzero integers b for which the 1-norm of [1 2; b 3] exceeds its infinity-norm.
% Solution: Work out both norms by hand, then check a range of b values with norm().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Hand Solution
% 1-norm        = largest absolute COLUMN sum = max(1 + |b|, 5)
% infinity-norm = largest absolute ROW sum    = max(3, |b| + 3) = |b| + 3
% If the 1-norm is 5, it is larger when 5 > |b| + 3, so |b| < 2.
% If the 1-norm is 1 + |b|, it can never exceed |b| + 3.

%% Check in MATLAB
for b = [-3:-1 1:6]                     % Skip b = 0 because b must be nonzero
    A = [1 2; b 3];
    fprintf('b = %2d: ||A||_1 = %g, ||A||_inf = %g\n',b,norm(A,1),norm(A,inf))
end
% ||A||_1 > ||A||_inf only for b = -1 and b = 1.

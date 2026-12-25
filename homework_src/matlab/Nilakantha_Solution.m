%% Numerical Methods: Approximating pi (Solution)
clear; clc; close all

tol = 1e-6;

%% a) Nilakantha series
approx = 3; n = 0;
while abs(approx - pi) >= tol
    n = n + 1;
    k = 2*n;
    approx = approx + (-1)^(n+1)*4/(k*(k+1)*(k+2));
end

%% b) Print results
fprintf('Nilakantha: %.8f after %d terms\n',approx,n)

%% c) Leibniz series
s = 0; m = 0;
while abs(4*s - pi) >= tol
    m = m + 1;
    s = s + (-1)^(m+1)/(2*m-1);
end
fprintf('Leibniz:    %.8f after %d terms\n',4*s,m)
% The Nilakantha series converges far faster.

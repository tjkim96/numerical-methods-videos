%% Approximating pi
% Problem: Add terms of the Nilakantha and Leibniz series until each is within 1e-6 of pi.
% Solution: Use a while loop for each series, since the number of terms is not known in advance.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

tol = 1e-6;                             % Largest acceptable absolute error

%% a) Nilakantha series
approx = 3;                             % The series starts at 3
n = 0;                                  % Number of terms added after the leading 3
while abs(approx - pi) >= tol           % Keep going while the error is too large
    n = n + 1;
    k = 2*n;                            % First factor in the denominator: 2, 4, 6, ...
    % (-1)^(n+1) alternates the sign: + for odd n, - for even n
    approx = approx + (-1)^(n+1)*4/(k*(k+1)*(k+2));
end

%% b) Print results
fprintf('Nilakantha: %.8f after %d terms\n',approx,n)

%% c) Leibniz series
s = 0;                                  % Running sum 1 - 1/3 + 1/5 - ... (equals pi/4)
m = 0;                                  % Number of terms added
while abs(4*s - pi) >= tol
    m = m + 1;
    s = s + (-1)^(m+1)/(2*m-1);         % 2*m-1 gives the odd numbers 1, 3, 5, ...
end
fprintf('Leibniz:    %.8f after %d terms\n',4*s,m)

% The Nilakantha series converges far faster: 62 terms instead of about one
% million. Its terms shrink like 1/n^3, while the Leibniz terms shrink like 1/n.

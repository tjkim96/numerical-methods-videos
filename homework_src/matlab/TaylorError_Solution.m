%% Truncation and Roundoff Error
% Problem: Approximate exp(x) with its Taylor series for x = 2 and x = -20 and study the error.
% Solution: Sum the series in a function, plot percent error vs. terms, and avoid cancellation for x = -20.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% a) x = 2 and b) x = -20
N = 1:100;                              % Numbers of terms to try
for x = [2 -20]                         % Repeat the study for each x
    err = zeros(size(N));
    for n = N
        % Percent error relative to MATLAB's exp()
        err(n) = abs(expSeries(x,n) - exp(x))/exp(x)*100;
    end
    % The error spans many orders of magnitude, so use a logarithmic y-axis
    figure; semilogy(N,err,'o-'); grid on
    xlabel('Number of Terms'); ylabel('Percent Error'); title(['x = ' num2str(x)])
    fprintf('x = %g: percent error with 100 terms = %.3g\n',x,err(end))
    if any(err < 1e-3)
        % find(...,1) returns the first index where the error is small enough
        fprintf('x = %g: first n with error below 0.001%% = %d\n',x,find(err < 1e-3,1))
    else
        fprintf('x = %g: the error never falls below 0.001%%\n',x)
    end
end

% For x = 2, the error is truncation error at first, so more terms help until
% it reaches the roundoff level.
% For x = -20, more terms do not fix the error. The largest terms are about
% 4e7, but the answer is about 2e-9. Large terms of alternating sign cancel,
% so roundoff in those terms is bigger than the answer: roundoff dominates.

%% c) Avoid cancellation
% exp(-20) = 1/exp(20), and every term in the series for exp(20) is positive,
% so nothing cancels.
better = 1/expSeries(20,100);
fprintf('1/expSeries(20,100) percent error: %.3g\n',abs(better - exp(-20))/exp(-20)*100)

%% Function
function s = expSeries(x,n)
% expSeries: sum of the first n terms of the Taylor series of exp(x).

s = 0;                                  % Running sum
term = 1;                               % First term: x^0/0! = 1
for k = 1:n
    s = s + term;
    % Get the next term from the current one: x^k/k! = x^(k-1)/(k-1)! * x/k.
    % This avoids computing large powers and factorials.
    term = term*x/k;
end
end

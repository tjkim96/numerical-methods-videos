%% Numerical Methods: Truncation and Roundoff Error (Solution)
clear; clc; close all

N = 1:100;
for x = [2 -20]
    err = zeros(size(N));
    for n = N
        err(n) = abs(expSeries(x,n) - exp(x))/exp(x)*100;
    end
    figure; semilogy(N,err,'o-'); grid on
    xlabel('Number of Terms'); ylabel('Percent Error'); title(['x = ' num2str(x)])
    fprintf('x = %g: percent error with 100 terms = %.3g\n',x,err(end))
    fprintf('x = %g: first n with error below 0.001%% = %d\n',x,min([find(err < 1e-3,1) NaN]))
end

%% c) Avoid cancellation
better = 1/expSeries(20,100);
fprintf('1/expSeries(20,100) percent error: %.3g\n',abs(better - exp(-20))/exp(-20)*100)
% For x = -20 large terms of alternating sign cancel, so roundoff dominates.

%% Function
function s = expSeries(x,n)
s = 0; term = 1;
for k = 1:n
    s = s + term;
    term = term*x/k;
end
end

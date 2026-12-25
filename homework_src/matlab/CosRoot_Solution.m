%% Numerical Methods: Root Finding by Bisection (Solution)
clear; clc; close all

f = @(x) cos(x) - x;

%% Graphs
figure; fplot(@cos,[0 2]); hold on; fplot(@(x) x,[0 2]); grid on; legend('cos(x)','x')
figure; fplot(f,[0 2]); grid on; yline(0); title('f(x) = cos(x) - x')

%% Three bisection iterations for two starting intervals
for guess = [0 0.5; 2 1]
    xl = guess(1); xu = guess(2); xr = NaN;
    fprintf('\nStarting interval [%g, %g]\n',xl,xu)
    for i = 1:3
        old = xr; xr = (xl + xu)/2;
        fprintf('%d  xl=%.4f xu=%.4f xr=%.4f f(xl)=%.4f f(xu)=%.4f f(xr)=%.4f ea=%.2f%%\n',...
            i,xl,xu,xr,f(xl),f(xu),f(xr),abs((xr-old)/xr)*100)
        if f(xl)*f(xr) < 0, xu = xr; else, xl = xr; end
    end
end

%% Numerical Methods: Braking Distance (Solution)
clear; clc; close all

v = [20 30 40 50 60 70 80]';
d = [6.2 11.8 18.9 28.4 38.7 51.6 65.3]';

types = {'poly1','poly2'};
for i = 1:2
    [fo,gof] = fit(v,d,types{i});
    fprintf('%s: R^2 = %.5f, d(100) = %.2f m\n',types{i},gof.rsquare,fo(100))
    coeffvalues(fo)
    figure; plot(fo,v,d); grid on
    xlabel('Speed (km/h)'); ylabel('Stopping Distance (m)'); title(types{i})
end
% The quadratic is better: braking energy grows with the square of speed.

%% Braking Distance
% Problem: Model the stopping distance of a car as a function of speed and predict it at 100 km/h.
% Solution: Fit a line and a quadratic with fit(), then compare their R^2 values and predictions.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

% fit() requires column vectors, so transpose both. It is part of the Curve Fitting Toolbox.
v = [20 30 40 50 60 70 80]';            % Speed [km/h]
d = [6.2 11.8 18.9 28.4 38.7 51.6 65.3]';   % Stopping distance [m]

%% a) Linear Fit, b) Quadratic Fit, and c) Predictions
types = {'poly1','poly2'};              % poly1 = straight line, poly2 = quadratic
for i = 1:2
    % fo = the fitted function, gof = goodness-of-fit statistics
    [fo,gof] = fit(v,d,types{i});
    % fo can be called like any function, so fo(100) is the prediction at 100 km/h
    fprintf('%s: R^2 = %.5f, d(100) = %.2f m\n',types{i},gof.rsquare,fo(100))
    coeffvalues(fo)                     % Coefficients, highest power first
    figure; plot(fo,v,d); grid on       % Fitted curve over the data
    xlabel('Speed (km/h)'); ylabel('Stopping Distance (m)'); title(types{i})
end

%% d) Analysis
% Units: each term must be in meters.
%   Line:      p1 [m/(km/h)], p2 [m]
%   Quadratic: p1 [m/(km/h)^2], p2 [m/(km/h)], p3 [m]
% The quadratic is better: braking energy grows with the square of speed.
% The line also predicts a negative distance at low speeds, which is impossible.
% 100 km/h is outside the measured range (20 to 80 km/h), so both predictions
% are extrapolations and should be used with caution.

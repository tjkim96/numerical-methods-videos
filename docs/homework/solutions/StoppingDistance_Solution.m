%% Braking Distance
% Problem: Model the stopping distance of a car as a function of speed and predict it at 100 km/h.
% Solution: Fit a line and a quadratic with fit(), then compare their R^2 values and predictions.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

% fit() requires column vectors, so transpose both. It is part of the Curve Fitting Toolbox.
v = [20 30 40 50 60 70 80]';            % Speed [km/h]
d = [6.2 11.8 18.9 28.4 38.7 51.6 65.3]';   % Stopping distance [m]

%% a) Linear Fit
% fo1 = the fitted function, gof1 = goodness-of-fit statistics. 'poly1' is a straight line.
[fo1,gof1] = fit(v,d,'poly1');
coefs1 = coeffvalues(fo1)               % Coefficients, highest power first
fprintf('Linear fit:    R^2 = %.5f\n',gof1.rsquare)

figure
plot(fo1,v,d); grid on                  % Fitted line over the data
xlabel('Speed (km/h)'); ylabel('Stopping Distance (m)'); title('Linear Fit')
legend('Data','Linear fit','Location','northwest')

%% b) Quadratic Fit
[fo2,gof2] = fit(v,d,'poly2');          % 'poly2' is a quadratic
coefs2 = coeffvalues(fo2)
fprintf('Quadratic fit: R^2 = %.5f\n',gof2.rsquare)

figure
plot(fo2,v,d); grid on
xlabel('Speed (km/h)'); ylabel('Stopping Distance (m)'); title('Quadratic Fit')
legend('Data','Quadratic fit','Location','northwest')

%% c) Predictions
% A fit can be called like any function, so fo1(100) is the prediction at 100 km/h.
fprintf('Predicted distance at 100 km/h: linear %.2f m, quadratic %.2f m\n',fo1(100),fo2(100))

%% d) Analysis
% Units: each term must be in meters.
%   Line:      p1 [m/(km/h)], p2 [m]
%   Quadratic: p1 [m/(km/h)^2], p2 [m/(km/h)], p3 [m]
% The quadratic is better: braking energy grows with the square of speed.
% The line also predicts a negative distance at low speeds, which is impossible.
% 100 km/h is outside the measured range (20 to 80 km/h), so both predictions
% are extrapolations and should be used with caution.

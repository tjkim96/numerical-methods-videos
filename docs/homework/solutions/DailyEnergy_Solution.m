%% Household Energy Use
% Problem: Summarize a year of household electricity data and compare it with a seasonal cosine model.
% Solution: Read the file with readmatrix(), use max()/min() with indices, and compute an RMS difference.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Load Data
% energy_data.csv must be in the current folder. readmatrix() skips the header row.
data = readmatrix('energy_data.csv');
day  = data(:,1);                       % Day of the year (column 1, all rows)
E    = data(:,2);                       % Daily energy use [kWh]

%% a) Statistics
E_mean = mean(E);
% The second output of max() and min() is the index where the extreme value occurs.
% That same index picks out the matching day.
[E_max,i_max] = max(E);
[E_min,i_min] = min(E);
fprintf('Mean use:    %.2f kWh\n',E_mean)
fprintf('Maximum use: %.2f kWh on day %d\n',E_max,day(i_max))
fprintf('Minimum use: %.2f kWh on day %d\n',E_min,day(i_min))

%% b) Model
E_avg = 24;                             % Average daily use [kWh]
E_amp = 7;                              % Seasonal amplitude [kWh]
d_peak = 200;                           % Day of peak use
w = 2*pi/365;                           % One cycle per year [rad/day]

% day is a vector, so this evaluates the model at every data point at once.
% Nothing depends on how many points the file contains.
E_model = E_avg + E_amp*cos(w*(day - d_peak));

% Root-mean-square, read from the inside out: square the differences, average, take the root.
% The .^ squares each element separately.
rms_diff = sqrt(mean((E - E_model).^2));
fprintf('RMS difference between model and data: %.2f kWh\n',rms_diff)

%% c) Plot
% 'ko' = black circles with no line, 'r-' = solid red line
plot(day,E,'ko',day,E_model,'r-','LineWidth',1.5)
grid on
xlabel('Day of Year'); ylabel('Energy Use (kWh)')
title('Daily Household Energy Use')
legend('Meter data','Model','Location','northwest')

%% d) Analysis
% The model follows the seasonal trend but not the day-to-day scatter,
% which comes from weather and household habits. The RMS difference (about
% 1.6 kWh) is small compared with the seasonal amplitude of 7 kWh.

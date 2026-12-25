%% Numerical Methods: Household Energy Use (Solution)
clear; clc; close all

%% Load Data
data = readmatrix('energy_data.csv');
day  = data(:,1);
E    = data(:,2);                       % Daily energy use [kWh]

%% a) Statistics
E_mean = mean(E);
[E_max,i_max] = max(E);
[E_min,i_min] = min(E);
fprintf('Mean use:    %.2f kWh\n',E_mean)
fprintf('Maximum use: %.2f kWh on day %d\n',E_max,day(i_max))
fprintf('Minimum use: %.2f kWh on day %d\n',E_min,day(i_min))

%% b) Model
E_avg = 24;  E_amp = 7;  d_peak = 200;  w = 2*pi/365;
E_model = E_avg + E_amp*cos(w*(day - d_peak));
rms_diff = sqrt(mean((E - E_model).^2));
fprintf('RMS difference between model and data: %.2f kWh\n',rms_diff)

%% c) Plot
plot(day,E,'ko',day,E_model,'r-','LineWidth',1.5)
grid on
xlabel('Day of Year'); ylabel('Energy Use (kWh)')
title('Daily Household Energy Use')
legend('Meter data','Model','Location','northwest')

%% d) Analysis
% The model follows the seasonal trend but not the day-to-day scatter,
% which comes from weather and household habits.

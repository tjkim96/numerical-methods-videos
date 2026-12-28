%% Battery Discharge
% Problem: Find when a battery drops below 3.3 V, and its time and mean voltage between 3.6 and 3.9 V.
% Solution: Compute the results with a loop and if statements, then again with logical indexing.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

load('BatteryData.mat')                 % Creates t [min] and V [V] in the workspace

%% a) Plot
plot(t,V,'LineWidth',1.5); grid on; hold on
yline(3.3,'r--'); xlabel('Time (min)'); ylabel('Voltage (V)')
title('Battery Discharge'); legend('Measured voltage','3.3 V limit')

%% b) Metrics using loops
t_low = NaN;                            % NaN means "not found yet"
count = 0;                              % Number of samples in the band
total = 0;                              % Sum of the voltages in the band
for i = 1:length(V)
    % isnan(t_low) is only true until the first low voltage is found, so
    % later samples cannot overwrite the first time.
    if V(i) < 3.3 && isnan(t_low)
        t_low = t(i);
    end
    % Both conditions must be true. MATLAB cannot use 3.6 <= V(i) <= 3.9.
    if V(i) >= 3.6 && V(i) <= 3.9
        count = count + 1;
        total = total + V(i);
    end
end
time_in_band = count*(t(2) - t(1));     % Samples times the (constant) time step [min]
mean_in_band = total/count;             % Average voltage in the band [V]
fprintf('First drop below 3.3 V: %.1f min\n',t_low)
fprintf('Time between 3.6 and 3.9 V: %.1f min\n',time_in_band)
fprintf('Mean voltage in that band: %.3f V\n',mean_in_band)

%% c) Without loops
% V < 3.3 is a vector of true/false values. find(...,1) returns the index of the first true.
t_low2 = t(find(V < 3.3,1));

% band is true wherever the voltage is in range. Use & (not &&) to compare vectors.
band = V >= 3.6 & V <= 3.9;
time_in_band2 = sum(band)*(t(2) - t(1));    % true counts as 1, so sum() counts samples
mean_in_band2 = mean(V(band));              % V(band) keeps only the samples in the band

% These match the three loop results above.
fprintf('Without loops: %.1f min, %.1f min, %.3f V\n',t_low2,time_in_band2,mean_in_band2)

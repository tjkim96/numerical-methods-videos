%% Numerical Methods: Battery Discharge (Solution)
clear; clc; close all

load('BatteryData.mat')                 % t [min], V [V]

%% a) Plot
plot(t,V,'LineWidth',1.5); grid on; hold on
yline(3.3,'r--'); xlabel('Time (min)'); ylabel('Voltage (V)')
title('Battery Discharge')

%% b) Metrics using loops
t_low = NaN; count = 0; total = 0;
for i = 1:length(V)
    if V(i) < 3.3 && isnan(t_low)
        t_low = t(i);
    end
    if V(i) >= 3.6 && V(i) <= 3.9
        count = count + 1;
        total = total + V(i);
    end
end
time_in_band = count*(t(2) - t(1));
mean_in_band = total/count;
fprintf('First drop below 3.3 V: %.1f min\n',t_low)
fprintf('Time between 3.6 and 3.9 V: %.1f min\n',time_in_band)
fprintf('Mean voltage in that band: %.3f V\n',mean_in_band)

%% c) Without loops
t_low2 = t(find(V < 3.3,1));
band = V >= 3.6 & V <= 3.9;
time_in_band2 = sum(band)*(t(2) - t(1));
mean_in_band2 = mean(V(band));
disp([t_low2 time_in_band2 mean_in_band2])

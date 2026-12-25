%% Numerical Methods: Cycling Power Zones (Solution)
clear; clc; close all

%% Read/Analyze Data
for j = 1:3
    data = readmatrix('RideData.xlsx','Sheet',['Ride ' num2str(j)]);
    t = data(:,1); P = data(:,2);
    [zone_time,is_endurance] = analyzeRide(P);
    fprintf('Ride %d zone times [s]: %d %d %d %d, endurance: %d\n',j,zone_time,is_endurance)

    figure
    subplot(2,1,1)
    plot(t/60,P); grid on
    xlabel('Time (min)'); ylabel('Power (W)'); title(['Ride ' num2str(j)])
    subplot(2,1,2)
    bar(1:4,zone_time); grid on
    xlabel('Power Zone'); ylabel('Time (s)')
end

%% Function
function [zone_time,is_endurance] = analyzeRide(P)
lower = [0 150 200 260];                % Lower limit of each zone [W]
zone_time = zeros(1,4);
for i = 1:length(P)
    z = find(P(i) >= lower,1,'last');
    zone_time(z) = zone_time(z) + 1;
end
is_endurance = sum(zone_time(1:2)) >= 0.8*sum(zone_time);
end

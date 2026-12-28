%% Cycling Power Zones
% Problem: Find the time spent in four power zones for three bike rides and label the endurance rides.
% Solution: Loop over the Excel sheets and call a function that sorts every power sample into a zone.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Read/Analyze Data
for j = 1:3
    % Build the sheet name ('Ride 1', 'Ride 2', 'Ride 3') from the loop counter
    data = readmatrix('RideData.xlsx','Sheet',['Ride ' num2str(j)]);
    t = data(:,1);                      % Time [s]
    P = data(:,2);                      % Power [W]
    [zone_time,is_endurance] = analyzeRide(P);
    % zone_time has four elements, so it fills the first four %d after the ride number
    fprintf('Ride %d zone times [s]: %d %d %d %d, endurance: %d\n',j,zone_time,is_endurance)

    % One figure per ride: power history on top, zone times below
    figure
    subplot(2,1,1)
    plot(t/60,P); grid on               % Convert seconds to minutes
    xlabel('Time (min)'); ylabel('Power (W)'); title(['Ride ' num2str(j)])
    subplot(2,1,2)
    bar(1:4,zone_time); grid on
    xlabel('Power Zone'); ylabel('Time (s)'); title('Time in Each Zone')
end
% Only Ride 1 is an endurance ride (is_endurance prints as 1 for true, 0 for false).

%% Function
function [zone_time,is_endurance] = analyzeRide(P)
% analyzeRide: Processes cycling power data.
%
% Input:
%   P:             power sampled once per second [W] (vector)
%
% Outputs:
%   zone_time:     time spent in zones 1 through 4 [s] (vector)
%   is_endurance:  true if zones 1 and 2 make up at least 80% of the ride

lower = [0 150 200 260];                % Lower limit of each zone [W]
zone_time = zeros(1,4);                 % Start every zone at 0 s
for i = 1:length(P)
    % The zone is the last lower limit that the power reaches.
    % Example: 210 W passes 0, 150, and 200 but not 260, so z = 3.
    z = find(P(i) >= lower,1,'last');
    zone_time(z) = zone_time(z) + 1;    % One sample = one second
end

% The comparison itself gives true or false, so no if statement is needed.
is_endurance = sum(zone_time(1:2)) >= 0.8*sum(zone_time);
end

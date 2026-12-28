%% SAMPLE Midterm Exam 2 (Part 2), Problem 1: Drone Velocity Data
% Problem: Compare two sets of drone velocity data: common times, displacements, and initial accelerations.
% Solution: Use intersect() to match times, trapz() to integrate, and forward differences to differentiate.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all; 

%% Load and plot data
load('DroneData_F23.mat');              % Loads t_Matt, v_Matt, t_Jaisohn, and v_Jaisohn
figure
plot(t_Matt,v_Matt,'ro')
grid on; hold on
plot(t_Jaisohn,v_Jaisohn,'kx')

xlabel('Time (s)')
ylabel('Drone Velocity (m/s)')
title('Drone Velocity Data')
legend('Matt Data','Jaisohn Data')

%% a) Compute number of overlapping times
% Two methods are shown. The first compares every pair of times with nested loops (commented out).
% Using for loops (scalar-based)
% common = 0;                                 % Number of common times
% for i=1:length(t_Matt)
%     for j=1:length(t_Jaisohn)
%         if t_Matt(i) == t_Jaisohn(j)              % Check if an element in t_Matt is in t_Jaisohn
%             common = common + 1;        % If so, increment common
%         end
%     end
% end

% Elegant method
% intersect() returns the values that appear in both vectors, and length() counts them.
common = length(intersect(t_Matt,t_Jaisohn))


%% b) Compute displacements
% Matt vs Jaisohn
% Displacement is the integral of velocity. trapz() accepts each set of times as-is,
% so the two data sets do not need to match.
y_Matt = trapz(t_Matt,v_Matt);
y_Jaisohn = trapz(t_Jaisohn,v_Jaisohn);
y_diff = abs(y_Matt-y_Jaisohn)


%% c) Compute accelerations at t=0
% Acceleration is the derivative of velocity. There is no data before the first point,
% so use the first two points (forward difference).
a_Jaisohn = (v_Jaisohn(2)-v_Jaisohn(1))/(t_Jaisohn(2)-t_Jaisohn(1));    % Forward diff
a_Matt = (v_Matt(2)-v_Matt(1))/(t_Matt(2)-t_Matt(1));                   % Forward diff

a_diff = abs(a_Jaisohn-a_Matt)

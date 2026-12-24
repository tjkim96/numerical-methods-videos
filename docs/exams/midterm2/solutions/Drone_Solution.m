%% ME 2004: Drone Integration/Differentiation (Solution)
clear; clc; close all; 

%% Load and plot data
load('DroneData_F23.mat');
figure
plot(t_Matt,v_Matt,'ro')
grid on; hold on
plot(t_Jaisohn,v_Jaisohn,'kx')

xlabel('Time (s)')
ylabel('Drone Velocity (m/s)')
title('Drone Velocity Data')
legend('Matt Data','Jaisohn Data')

%% 1) Compute number of overlapping times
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
common = length(intersect(t_Matt,t_Jaisohn))


%% 2) Compute displacements
% Matt vs Jaisohn
y_Matt = trapz(t_Matt,v_Matt);
y_Jaisohn = trapz(t_Jaisohn,v_Jaisohn);
y_diff = abs(y_Matt-y_Jaisohn)


%% 3) Compute accelerations at t=0
a_Jaisohn = (v_Jaisohn(2)-v_Jaisohn(1))/(t_Jaisohn(2)-t_Jaisohn(1));    % Forward diff
a_Matt = (v_Matt(2)-v_Matt(1))/(t_Matt(2)-t_Matt(1));                   % Forward diff

a_diff = abs(a_Jaisohn-a_Matt)

%% SAMPLE Midterm Exam 2 (Part 2), Problem 5: Airplane Fuel
% Problem: Use fuel flow data from takeoff to find the elevator time, the reachable airports, and a fuel score.
% Solution: Integrate with trapz() and cumtrapz(), compare distances, and apply forward/backward differences.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all;

%% Load/Plot Data
load('Data_FinalF23.mat')               % Loads t [s] and dFdt [gal/s]

figure
plot(t,dFdt,'.-')
grid on
xlabel('Time After Departure (s)')
ylabel('Rate of Fuel Usage (gal/s)')
title('Figure 1: Fuel Consumption Rate Data')


%% a) Time to Elevator Change
% The strategy is to compute the fuel consumption over time, then see at what time we have used 764
% gallons of fuel. The fuel consumption over time is computed via cumulatively applying the
% trapezoidal rule across the dataset. 
totFuelUsed = trapz(t,dFdt);    % Total fuel consumed
fuelUsed = cumtrapz(t,dFdt);    % Total fuel consumed (cumulative)
elevator = 764;                 % Elevator adjusts when 764 gallons have been spent 

% Plot fuelUsed
figure
plot(t,fuelUsed,'.-')
grid on; hold on
yline(elevator,'r--','linewidth',1.5);
xlabel('Time After Takeoff (s)')
ylabel('Total Fuel Used (gal)')
title('Figure 2: Cumulative Fuel Consumption After Departure')
legend('Fuel Consumption','Elevator Adjustment','location','southeast')

% By inspection, we can deduce that we have spent 764 gallons of fuel at t = ~63 s.
% Interpolate to compute the time. The usual roles of x and y are swapped because we know the fuel
% used and want the time.
t_elevator = interp1(fuelUsed,t,elevator);
t_elevator = round(t_elevator)          % Nearest second


%% b) Where to Land?
% Recall that int{C*f(x) dx} = C*int{f(x) dx} since C is a constant. 

C = [593 628]*10;                       % Smallest and largest possible values of C
totDist = C*totFuelUsed                 % Total range for each value of C [m]

distTraveled = 3.5e5;               % How far the plane has traveled at the time of the storm

% Now we need to know how far the plane can travel from its current position. There are two possible
% distances, one for each value of C. Obviously, we assume the worst-case scenario and choose the
% smaller of the two remaining distances. (This corresponds to the smaller C value, since d_tot is
% proportional to C)
distLeft = min(totDist - distTraveled)   

% We know how much farther the plane can fly, so now we need compare that value to the distances to
% each airport. 
airports = {'AWC';'BRH';'CYD';'DGL';'ETQ'};
airportDist = 1e6*[4.6 5.9 5.6 5.1 5.2]';
% The comparison is done for every airport at once and gives a true/false vector
canLand = (distLeft >= airportDist);
table(airports,canLand)

% Thus, we can definitely land at AWC and DGL. If C = 6280, we could also land at ETQ, but since we
% don't know C for sure, we have to assume C = 5930.

%% c) Fuel Score
% The time steps in this dataset are NOT constant, so numericDerivatives(), which uses the first
% step for every point, would give the wrong answer. Only two differences are needed, so compute
% each one with its own time step.
fd = (dFdt(2) - dFdt(1))/(t(2) - t(1));             % Forward difference at the first point
bd = (dFdt(end) - dFdt(end-1))/(t(end) - t(end-1)); % Backward difference at the last point
fuel_score = abs(fd + bd)                           % Absolute value of the sum [gal/s^2]

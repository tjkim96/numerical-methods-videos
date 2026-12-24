%% ME 2004: Airplane Fuel (Solution)
clear; clc; close all;

%% Load/Plot Data
load('Data_FinalF23.mat')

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

% By inspection, we can deduce that we have spent 764 gallons of fuel at = ~63 s. 
% There's a data point nearby that we could also use: t = 63.2268 s
t_elevator = 63.2268


%% b) Where to Land?
% Recall that int{C*f(x) dx} = C*int{f(x) dx} since C is a constant. 

C = [593 628]*10;
totDist = C*totFuelUsed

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
canLand = (distLeft >= airportDist);
table(airports,canLand)

% Thus, we can definitely land at AWC and DGL. If C = 6280, we could also land at ETQ, but since we
% don't know C for sure, we have to assume C = 5390. 

%% c) Fuel Score
fuel_economy = numericDerivatives(t,dFdt);
fuel_score = abs(fuel_economy(1)) + abs(fuel_economy(end))

figure
plot(t,fuel_economy,'.-')
grid on; hold on
xlabel('Time After Takeoff (s)')
ylabel('Rate of Change of Fuel Usage (gal/s^2)')
title('Figure 3: Fuel Score')

%% ME 2004: RLC Circuit (Solution)
clear; clc; close all

%% System Parameters
L = 1;              % Inductance
C = 0.2;            % Capacitance
R = 4;              % Resistance

dt = 0.1;           % Time step
tmax = 10;          % Time increment (fiddle with this)

%% Solve ODE
% Initial conditions
Q0 = 0;             % Q at t = 0
dQdt0 = 0;          % dQdt at t = 0

% Define the applied voltage step function, E(t)
E = @(t) 12*heaviside(t-4);

% Define the initial value vector
% U is Q, V is dQdt
UV0 = [Q0;
    dQdt0];

% Define the system of ODEs
% U is Q, V is dQdt
% UV(1) is U, UV(2) is V 
dUVdt = @(t, UV) [UV(2);
    (1/L)*(E(t) - R*UV(2) - (1/C)*UV(1))];
tspan = 0:dt:tmax;
[t,UV] = ode45(dUVdt, tspan, UV0);

% Parse results
Q = UV(:,1);
dQdt = UV(:,2);

%% Plots
figure
plot(t,Q)
grid on; hold on

title("Capacitor Charge")
xlabel("Time, t")
ylabel("Q(t), C")


figure
plot(t,dQdt)
grid on; hold on

title("Circuit Current")
xlabel("Time, t")
ylabel("I(t), Amps")

%% Steady-State
Qss = Q(end)            % steady-state charge
dQdtss = dQdt(end)      % steady-state current

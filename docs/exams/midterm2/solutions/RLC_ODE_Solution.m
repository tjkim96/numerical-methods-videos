%% SAMPLE Midterm Exam 2 (Part 2), Problem 3: RLC Circuit
% Problem: Find the charge and current in an RLC circuit after a 12 V step is applied at t = 4.
% Solution: Rewrite the second-order ODE as two first-order ODEs and solve them with ode45().
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% System Parameters
L = 1;              % Inductance
C = 0.2;            % Capacitance
R = 4;              % Resistance

dt = 0.1;           % Time step
tmax = 10;          % Time increment (fiddle with this)

%% a) Solve ODE
% Initial conditions
Q0 = 0;             % Q at t = 0
dQdt0 = 0;          % dQdt at t = 0

% Define the applied voltage step function, E(t)
% heaviside(t-4) is 0 before t = 4 and 1 after, so the voltage jumps from 0 to 12.
% heaviside() requires the Symbolic Math Toolbox.
E = @(t) 12*heaviside(t-4);

% Define the initial value vector
% U is Q, V is dQdt
UV0 = [Q0;
    dQdt0];

% Define the system of ODEs
% U is Q, V is dQdt
% UV(1) is U, UV(2) is V 
% Row 1: dU/dt = V (by definition)
% Row 2: solve L*Q'' + R*Q' + (1/C)*Q = E for Q''
dUVdt = @(t, UV) [UV(2);
    (1/L)*(E(t) - R*UV(2) - (1/C)*UV(1))];
tspan = 0:dt:tmax;
[t,UV] = ode45(dUVdt, tspan, UV0);

% Parse results
% Each column of UV is one variable and each row is one time
Q = UV(:,1);
dQdt = UV(:,2);

%% b) Plots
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

%% c) and d) Steady-State
% The last values approximate steady state. Check: when Q' = Q'' = 0, the ODE gives
% Q = C*E = 0.2*12 = 2.4. The capacitor is then fully charged, so no current flows.
Qss = Q(end)            % steady-state charge
dQdtss = dQdt(end)      % steady-state current

%% Numerical Methods: Simply Supported Beam
clear; clc; close all

E = 200e9;          % Young's modulus [Pa]
I = 8e-6;           % Area moment of inertia [m^4]
L = 4;              % Beam length [m]
W = 5000;           % Point load [N]
x = 0:0.01:L;       % Positions along the beam [m]

%% Tests with assert()


%% Parameter Study


%% Analysis


%% Function
function y = simpleBeam(E,I,L,a,W,x)
% simpleBeam: deflection of a simply supported beam with a point load at x = a.
% Output y [m] is negative downward and has the same size as x.



end

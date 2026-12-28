%% Interpolating a Steam Table
% Problem: Estimate the saturation pressure and hfg of water at temperatures between table entries.
% Solution: Wrap interp1() in a function and compare linear and spline interpolation.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Table Data
T    = [100 120 140 160 180 200];                        % Temperature [degC]
P    = [101.42 198.67 361.53 618.23 1002.8 1554.9];      % Saturation pressure [kPa]
hfg  = [2256.4 2202.1 2144.3 2082.0 2014.2 1939.8];      % Enthalpy of vaporization [kJ/kg]

%% b) Estimates at 150 degC
% Call the function once per method.
[P_lin,h_lin] = steamProps(150,T,P,hfg,'linear');
[P_spl,h_spl] = steamProps(150,T,P,hfg,'spline');
fprintf('Linear: P = %.2f kPa, hfg = %.2f kJ/kg\n',P_lin,h_lin)
fprintf('Spline: P = %.2f kPa, hfg = %.2f kJ/kg\n',P_spl,h_spl)

%% c) Plots
Tf = 100:1:200;                         % Fine temperature grid for smooth curves [degC]
[Pl,~] = steamProps(Tf,T,P,hfg,'linear');   % ~ ignores the output that is not needed
[Ps,~] = steamProps(Tf,T,P,hfg,'spline');
plot(T,P,'ko',Tf,Pl,'b-',Tf,Ps,'r--'); grid on
xlabel('Temperature (^oC)'); ylabel('Saturation Pressure (kPa)')
title('Saturation Pressure of Water')
legend('Table','Linear','Spline','Location','northwest')

% Trust the spline more for pressure. Pressure curves upward with temperature,
% so straight lines between the points overestimate it (490 vs. 476 kPa at 150 degC).
% hfg is nearly a straight line, so the two methods almost agree.

%% Function
function [Pi,hfgi] = steamProps(Ti,T,P,hfg,method)
% steamProps: interpolate saturation pressure and enthalpy of vaporization.
%   Ti:         temperature(s) at which to interpolate [degC]
%   T, P, hfg:  table values
%   method:     any interp1() method, such as 'linear' or 'spline'

Pi   = interp1(T,P,Ti,method);          % interp1(x data, y data, new x, method)
hfgi = interp1(T,hfg,Ti,method);
end

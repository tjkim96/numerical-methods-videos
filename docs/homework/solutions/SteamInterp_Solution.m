%% Numerical Methods: Saturated Steam Interpolation (Solution)
clear; clc; close all

T    = [100 120 140 160 180 200];
P    = [101.42 198.67 361.53 618.23 1002.8 1554.9];
hfg  = [2256.4 2202.1 2144.3 2082.0 2014.2 1939.8];

%% b) Estimates at 150 degC
for method = {'linear','spline'}
    [Pi,hi] = steamProps(150,T,P,hfg,method{1});
    fprintf('%s: P = %.2f kPa, hfg = %.2f kJ/kg\n',method{1},Pi,hi)
end

%% c) Plots
Tf = 100:1:200;
[Pl,~] = steamProps(Tf,T,P,hfg,'linear');
[Ps,~] = steamProps(Tf,T,P,hfg,'spline');
plot(T,P,'ko',Tf,Pl,'b-',Tf,Ps,'r--'); grid on
xlabel('Temperature (^oC)'); ylabel('Saturation Pressure (kPa)')
legend('Table','Linear','Spline','Location','northwest')

%% Function
function [Pi,hfgi] = steamProps(Ti,T,P,hfg,method)
Pi   = interp1(T,P,Ti,method);
hfgi = interp1(T,hfg,Ti,method);
end

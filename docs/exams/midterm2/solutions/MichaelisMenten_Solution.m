%% ME 2004: Michaelis-Menten Model (Solution)
clear; clc; close all

%% Parameters
S0 = 8;                 % Initial substrate level [mol/L]
vm = 0.7;               % Max uptake rate [mol/L/d]
ks = 2.5;               % Half-saturation constant [mol/L]

%% Loop and Plot
f = @(t,S) S0 - vm*t + ks*log(S0./S) - S;
t = linspace(0,40);
S = 0*t;                % Preallocate S vector

for i=1:length(t)
    S(i) = fzero(@(S) f(t(i),S),[1e-3 12]);     % Initial guesses were obtained by plotting!!
end

plot(t,S,'LineWidth',2)
grid on; hold on

xlabel('Time (day)')
ylabel('Substrate Concentration (mol/L)')
title('Michaelis-Menten Model')
set(gcf,'position',[600 85 955  765])   % May have to change this on your computer

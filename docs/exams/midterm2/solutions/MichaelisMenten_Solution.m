%% SAMPLE Midterm Exam 2 (Part 2), Problem 6: Michaelis-Menten Model
% Problem: Plot the substrate concentration S over time for an enzyme reaction.
% Solution: S cannot be isolated, so move everything to one side and solve for S with fzero() at each time.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% Parameters
S0 = 8;                 % Initial substrate level [mol/L]
vm = 0.7;               % Max uptake rate [mol/L/d]
ks = 2.5;               % Half-saturation constant [mol/L]

%% Loop and Plot
% S appears both inside and outside of the logarithm. At each time, the root of f is S.
f = @(t,S) S0 - vm*t + ks*log(S0./S) - S;
t = linspace(0,40);                     % 100 evenly spaced times from 0 to 40 days
S = 0*t;                % Preallocate S vector

for i=1:length(t)
    % fzero() needs a function of one variable, so fix the time at t(i) and leave S unknown.
    % The two-element guess is a bracket: f must have opposite signs at its ends.
    S(i) = fzero(@(S) f(t(i),S),[1e-3 12]);     % Initial guesses were obtained by plotting!!
end

plot(t,S,'LineWidth',2)
grid on; hold on

xlabel('Time (day)')
ylabel('Substrate Concentration (mol/L)')
title('Michaelis-Menten Model')
% S falls almost in a straight line at first, then levels off as the substrate runs out.
set(gcf,'position',[600 85 955  765])   % May have to change this on your computer

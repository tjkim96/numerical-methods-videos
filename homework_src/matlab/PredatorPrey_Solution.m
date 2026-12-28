%% Predator and Prey
% Problem: Solve the Lotka-Volterra equations and study the effect of the prey growth rate.
% Solution: Solve the two coupled ODEs with ode45(), then repeat for three growth rates.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

a = 1.1;                                % Prey growth rate
b = 0.4;                                % Rate at which predators eat prey
c = 0.1;                                % Predator growth per prey eaten
d = 0.4;                                % Predator death rate
opts = odeset('RelTol',1e-6,'AbsTol',1e-6);

% z(1) = prey (x) and z(2) = predators (y). The growth rate a is an input so that
% it can be changed in part d.
rhs = @(t,z,a) [a*z(1) - b*z(1)*z(2); c*z(1)*z(2) - d*z(2)];

%% a) Solve and plot
% ode45() needs a function of (t,z) only, so @(t,z) rhs(t,z,a) fixes the value of a.
[t,z] = ode45(@(t,z) rhs(t,z,a),0:0.01:50,[10; 5],opts);
figure; plot(t,z); grid on; xlabel('t (years)'); ylabel('Population')
title('Predator and Prey Populations'); legend('Prey','Predators')

%% b) Phase-plane plot and c) Equilibrium
% Plot one population against the other. The closed loop shows that the cycle repeats.
% At equilibrium both derivatives are zero: a = b*y and c*x = d, so x = d/c, y = a/b.
figure; plot(z(:,1),z(:,2)); grid on; hold on; plot(d/c,a/b,'ko')
xlabel('Prey'); ylabel('Predators'); title('Phase-Plane Plot')
legend('Solution','Equilibrium')
fprintf('Equilibrium: prey = %g, predators = %g\n',d/c,a/b)
fprintf('Peak prey = %.2f, peak predators = %.2f\n',max(z))     % max() works on each column

%% d) Parameter study
figure; hold on; grid on
for av = [0.8 1.1 1.4]                  % Prey growth rates to try
    [t,z] = ode45(@(t,z) rhs(t,z,av),0:0.01:50,[10; 5],opts);
    plot(t,z(:,2))                      % Predators only
    fprintf('a = %.1f: mean prey = %.2f, mean predators = %.2f\n',av,mean(z))
end
xlabel('t (years)'); ylabel('Predators')
title('Effect of the Prey Growth Rate'); legend('a = 0.8','a = 1.1','a = 1.4')

% Faster-growing prey benefits the PREDATORS on average. The predator equilibrium
% a/b rises with a, but the prey equilibrium d/c does not depend on a at all.
% (Over one full cycle, the mean prey is exactly d/c = 4. The printed means differ a
% little because 50 years is not a whole number of cycles.)

%% Numerical Methods: Predator and Prey (Solution)
clear; clc; close all

a = 1.1; b = 0.4; c = 0.1; d = 0.4;
opts = odeset('RelTol',1e-6,'AbsTol',1e-6);
rhs = @(t,z,a) [a*z(1) - b*z(1)*z(2); c*z(1)*z(2) - d*z(2)];

[t,z] = ode45(@(t,z) rhs(t,z,a),0:0.01:50,[10; 5],opts);
figure; plot(t,z); grid on; xlabel('t (years)'); ylabel('Population'); legend('Prey','Predators')
figure; plot(z(:,1),z(:,2)); grid on; hold on; plot(d/c,a/b,'ko')
xlabel('Prey'); ylabel('Predators')
fprintf('Equilibrium: prey = %g, predators = %g\n',d/c,a/b)
fprintf('Peak prey = %.2f, peak predators = %.2f\n',max(z))

figure; hold on; grid on
for av = [0.8 1.1 1.4]
    [t,z] = ode45(@(t,z) rhs(t,z,av),0:0.01:50,[10; 5],opts);
    plot(t,z(:,2))
    fprintf('a = %.1f: mean predators = %.2f\n',av,mean(z(:,2)))
end
xlabel('t (years)'); ylabel('Predators'); legend('a = 0.8','a = 1.1','a = 1.4')

%% Numerical Methods: Nonlinear Pendulum (Solution)
clear; clc; close all

L = 1; g = 9.81; tspan = 0:0.001:10;
nonlin = @(t,z) [z(2); -(g/L)*sin(z(1))];
lin    = @(t,z) [z(2); -(g/L)*z(1)];
opts = odeset('RelTol',1e-8,'AbsTol',1e-8);

angles = [10 90];
for i = 1:2
    z0 = [deg2rad(angles(i)); 0];
    [t,zn] = ode45(nonlin,tspan,z0,opts);
    [~,zl] = ode45(lin,tspan,z0,opts);
    subplot(2,1,i)
    plot(t,rad2deg(zn(:,1)),t,rad2deg(zl(:,1)),'--'); grid on
    xlabel('t (s)'); ylabel('\theta (deg)'); legend('Nonlinear','Linear')
    title(['\theta_0 = ' num2str(angles(i)) ' deg'])
    % Period: time between successive downward zero crossings
    w = zn(:,1);
    idx = find(w(1:end-1) > 0 & w(2:end) <= 0);
    fprintf('%d deg: nonlinear period %.3f s, linear %.3f s\n',...
        angles(i),mean(diff(t(idx))),2*pi*sqrt(L/g))
end

%% Numerical Methods: Suspension Design (Solution)
clear; clc; close all

m = 300; k = 18000; u = 0.05; t = 0:0.001:3;
opts = odeset('RelTol',1e-6,'AbsTol',1e-6);

cv = 1000:10:4000; ok = false(size(cv));
for i = 1:length(cv)
    [~,z] = ode45(@(t,z) [z(2); (k*(u - z(1)) - cv(i)*z(2))/m],t,[0; 0],opts);
    x = z(:,1);
    overshoot = (max(x) - u)/u*100;
    settle = t(find(abs(x - u) > 0.02*u,1,'last'));
    rise = t(find(x >= u,1));
    ok(i) = ~isempty(rise) && overshoot <= 20 && settle <= 1 && rise <= 0.36;
end
fprintf('Acceptable damping: %d to %d N s/m\n',min(cv(ok)),max(cv(ok)))

c = 2600;
[~,z] = ode45(@(t,z) [z(2); (k*(u - z(1)) - c*z(2))/m],t,[0; 0],opts);
plot(t,z(:,1),'LineWidth',2); grid on; hold on
yline(u,'k--'); yline(1.2*u,'r:'); xlabel('t (s)'); ylabel('x (m)')

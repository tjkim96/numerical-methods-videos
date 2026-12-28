%% Suspension Design
% Problem: Choose a damper for a car driving onto a curb, with limits on overshoot, settling, and rise time.
% Solution: Simulate many damping values with ode45() and keep the ones that meet every requirement.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

m = 300;                                % Mass supported by one wheel [kg]
k = 18000;                              % Spring stiffness [N/m]
u = 0.05;                               % Curb height [m]
t = 0:0.001:3;                          % Time [s]
opts = odeset('RelTol',1e-6,'AbsTol',1e-6);

%% a) Response for One Damping Value
% z(1) = body height x and z(2) = its velocity.
% Solve m*x'' + c*x' + k*x = k*u for the acceleration to get the second row.
c = 1500;                               % First guess [N s/m]
[~,z] = ode45(@(t,z) [z(2); (k*(u - z(1)) - c*z(2))/m],t,[0; 0],opts);
figure; plot(t,z(:,1),'LineWidth',2); grid on; hold on
yline(u,'k--'); yline(1.2*u,'r:')       % Curb height and 20% overshoot limit
xlabel('t (s)'); ylabel('x (m)'); title('Body Height, c = 1500 N s/m'); ylim([0 0.07])
legend('Body height','Curb height','20% overshoot limit')
% This guess is too small: the body overshoots the limit, so more damping is needed.

%% b) Sweep the Damping Coefficient
cv = 1000:10:4000;                      % Damping values to try [N s/m]
ok = false(size(cv));                   % Will be true for each acceptable design
for i = 1:length(cv)
    [~,z] = ode45(@(t,z) [z(2); (k*(u - z(1)) - cv(i)*z(2))/m],t,[0; 0],opts);
    x = z(:,1);

    % Requirement 1: overshoot, as a percent of the curb height
    overshoot = (max(x) - u)/u*100;
    % Requirement 2: settling time = the LAST time x is outside the 2% band
    settle = t(find(abs(x - u) > 0.02*u,1,'last'));
    % Requirement 3: rise time = the FIRST time x reaches the curb height
    rise = t(find(x >= u,1));

    % rise is empty if the body never reaches u. Checking ~isempty(rise) first
    % rejects that design, since && stops at the first false condition.
    ok(i) = ~isempty(rise) && overshoot <= 20 && settle <= 1 && rise <= 0.36;
end

%% c) Acceptable Range
% cv(ok) keeps only the acceptable damping values
fprintf('Acceptable damping: %d to %d N s/m\n',min(cv(ok)),max(cv(ok)))

%% d) Final Design
c = 2600;                               % Near the middle of the acceptable range [N s/m]
[~,z] = ode45(@(t,z) [z(2); (k*(u - z(1)) - c*z(2))/m],t,[0; 0],opts);
figure; plot(t,z(:,1),'LineWidth',2); grid on; hold on
% Dashed line = curb height, dotted line = 20% overshoot limit
yline(u,'k--'); yline(1.2*u,'r:')
xlabel('t (s)'); ylabel('x (m)'); title('Final Design, c = 2600 N s/m'); ylim([0 0.07])
legend('Body height','Curb height','20% overshoot limit','Location','southeast')

% Trade-off: less damping lets the body bounce longer, so it settles too slowly
% (the lower limit). More damping slows the initial rise (the upper limit).
% A value near the middle leaves some margin for both.

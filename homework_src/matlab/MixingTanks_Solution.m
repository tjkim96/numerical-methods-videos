%% Numerical Methods: Mixing Tanks (Solution)
clear; clc; close all

A = [ 8  0 -2;                          % Tank 1
     -8  9  0;                          % Tank 2
      0 -9 11];                         % Tank 3
rhs = @(ca,cb) [6*ca; 0; 2*cb];

%% b) Base case
Ai = inv(A);
c = Ai*rhs(10,25);
fprintf('c1 = %.3f, c2 = %.3f, c3 = %.3f mg/m^3\n',c)

%% c) Parameter study
ca = 0:30; C = zeros(3,length(ca));
for i = 1:length(ca), C(:,i) = Ai*rhs(ca(i),25); end
plot(ca,C,'LineWidth',2); grid on
xlabel('c_a (mg/m^3)'); ylabel('Concentration (mg/m^3)')
legend('c_1','c_2','c_3','Location','northwest')

%% d) Superposition
dc = Ai*[6*(-4); 0; 2*(10)];
fprintf('Changes: %.3f, %.3f, %.3f mg/m^3\n',dc)

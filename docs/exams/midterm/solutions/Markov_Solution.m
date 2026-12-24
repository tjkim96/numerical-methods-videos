%% ME 2004: Markov Matrices (Solution)
% Description: This script calculates the progression of a Markov Chain. 
clear; clc; close all;

%% a) Markov Chain
A = [8 3;
    2 7]/10;        % Markov Matrix
u0 = [1 0]';        % Initial vector

% A for loop is used to repeatedly compute the product u_{i+1} = A*u_i.
num_iter = 15;                      % Desired number of iterations
u = [u0 zeros(2,num_iter-1)];       % Initialize a matrix storing each iteration's u vector

% Now we iterate!
for i=1:num_iter
    u(:,i+1) = A*u(:,i);
end

% Print u_ss
u_ss = u(:,end)
uss_bounds = u_ss*[0.95 1.05]
% This means at steady-state, there is a 60% chance P will occur and 40% chance Q will occur.



% Plot
figure
plot(0:num_iter,u,'d:','linewidth',2)
grid on; hold on
yline(reshape(uss_bounds,1,4),'k--','linewidth',1.5)

xlabel('Iteration Number (ND)','fontsize',14,'Interpreter','latex')
ylabel('$\textbf{u}$ Vector Components','fontsize',14,'Interpreter','latex')
title('A Simple Markov Process','fontsize',14,'Interpreter','latex')
legend('$\textbf{u}_{i,1}$','$\textbf{u}_{i,2}$','fontsize',14,'Interpreter','latex')

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

%% b) Required Iterations
req1 = find(u(1,:) <= max(uss_bounds,[],"all"),1)-1
req2 = find(u(2,:) >= min(uss_bounds,[],"all"),1)-1
% It takes 4 iterations for the first component to reach 95% of u_ss 
% and 5 iterations for the second component to reach 95% of u_ss. 

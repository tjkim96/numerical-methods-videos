%% Midterm Exam 1 (Part 2), Problem 1: Markov Matrices
% Problem: Track how two probabilities change as a Markov matrix is applied to them 15 times.
% Solution: Compute u_(i+1) = A*u_i in a for loop, store and plot every step, and find when u nears steady state.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all;

%% a) Markov Chain
% Each column of A adds up to 1, so the probabilities in u always add up to 1.
A = [8 3;
    2 7]/10;        % Markov Matrix
u0 = [1 0]';        % Initial vector

% A for loop is used to repeatedly compute the product u_{i+1} = A*u_i.
num_iter = 15;                      % Desired number of iterations
u = [u0 zeros(2,num_iter)];         % Initialize a matrix storing u_0 plus each iteration's u vector

% Now we iterate!
% Column 1 of u holds u_0, so column i+1 holds iteration i
for i=1:num_iter
    u(:,i+1) = A*u(:,i);
end

% The last column is close enough to steady state after 15 iterations
% Print u_ss
u_ss = u(:,end)
% Column 1 = 95% of each steady-state value, column 2 = 105%
uss_bounds = u_ss*[0.95 1.05]
% This means at steady-state, there is a 60% chance P will occur and 40% chance Q will occur.



% Plot
figure
plot(0:num_iter,u,'d:','linewidth',2)
grid on; hold on
% yline() needs a vector, so reshape the 2x2 matrix of bounds into a row
yline(reshape(uss_bounds,1,4),'k--','linewidth',1.5)

xlabel('Iteration Number (ND)','fontsize',14,'Interpreter','latex')
ylabel('$\textbf{u}$ Vector Components','fontsize',14,'Interpreter','latex')
title('A Simple Markov Process','fontsize',14,'Interpreter','latex')
legend('$\textbf{u}_{i,1}$','$\textbf{u}_{i,2}$','fontsize',14,'Interpreter','latex')

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[988 196 881 714])   % Will probably need to change this on your computer

%% b) Required Iterations
% The first component falls from 1 to 0.6, so find when it drops below its upper bound
% (0.63, row 1, column 2). The second rises from 0 to 0.4, so find when it passes its
% lower bound (0.38, row 2, column 1). Neither one turns around, so both stay within 5% after that.
% find(...,1) returns the first matching column. Subtract 1 because column 1 is iteration 0.
req1 = find(u(1,:) <= uss_bounds(1,2),1)-1
req2 = find(u(2,:) >= uss_bounds(2,1),1)-1
% It takes 4 iterations for the first component to come within 5% of its steady-state value
% and 5 iterations for the second component.

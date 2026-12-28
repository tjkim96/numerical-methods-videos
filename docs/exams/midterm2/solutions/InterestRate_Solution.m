%% Midterm Exam 2 (Part 2), Problem 2: Loan Interest Rate
% Problem: Find the interest rate of a loan from the amount borrowed, the annual payment, and the number of years.
% Solution: The rate cannot be isolated, so solve for it with fzero() in a function, then sweep A and n.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% b) Function Call
P = 25e3;                               % Amount borrowed [$]
A = 5e3;                                % Annual repayment [$]
n = 30;                                 % Number of years
i = interest(P,A,n)

%% c) Plot
A_vec = [5:5:20]*1e3;                   % Annual repayments to try [$]
n_vec = 5:25;                           % Numbers of years to try
i_vec = zeros(length(n_vec),length(A_vec));    % One row per n, one column per A

% Nested loops cover every combination of n and A. From here on, i is a loop counter,
% not the interest rate from part (b).
for i=1:length(n_vec)
    for j=1:length(A_vec)
        i_vec(i,j) = interest(P,A_vec(j),n_vec(i));
    end
end

figure
% Each column of i_vec (one value of A) becomes one curve
plot(n_vec,i_vec,'s-','LineWidth',2)
grid on; hold on

xlabel("Years",'fontsize',14,'Interpreter','latex')
ylabel("Interest Rate",'fontsize',14,'Interpreter','latex')
title("Simple Interest",'fontsize',14,'Interpreter','latex')
legend([repmat('$A = \$ $',length(A_vec),1) num2str(A_vec')], ...
    'Interpreter','latex','fontsize',14,'location','northwest')
ylim([0 1])

set(gca,'TickLabelInterpreter','latex')
% set(gcf,'Position',[940 238 881 714])   % Will probably need to change this on your computer


%% Function
function i = interest(P,A,n)
% interest: Computes the interest rate of a lump sum repaid over time.
% 
% Inputs:
%   P:      Principal amount of money borrowed [$] (scalar)
%   A:      Annual repayment [$] (scalar)
%   n:      Number of years [ND] (scalar)
% 
% Outputs:
%   i:      Interest rate [ND] (scalar)

% Two equivalent ways to set up the function are shown. The first (commented out) passes P, A,
% and n as inputs. The second uses the values of P, A, and n that already exist in this function.
% func = @(i,P,A,n) P*((i.*(1+i).^n)./((1+i).^n - 1)) - A;
% 
% fplot(@(i) func(i,P,A,n),[1e-3 1])
% grid on; hold on
% 
% i = fzero(@(i) func(i,P,A,n),0.01);

% Move A to the other side of the formula so that the root of func is the interest rate
func = @(i) P*((i.*(1+i).^n)./((1+i).^n - 1)) - A;

% Plot func to see roughly where it crosses zero, which helps to choose the initial guess
fplot(func,[1e-3 1])
grid on; hold on

% Start near 1% interest
i = fzero(func,0.01);
end

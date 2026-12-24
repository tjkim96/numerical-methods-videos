%% ME 2004: Interest Rate (Solution)
clear; clc; close all

%% Function Call
P = 25e3;
A = 5e3;
n = 30;
i = interest(P,A,n)

%% Plot
A_vec = [5:5:20]*1e3;
n_vec = 5:25;
i_vec = zeros(length(n_vec),length(A_vec));

for i=1:length(n_vec)
    for j=1:length(A_vec)
        i_vec(i,j) = interest(P,A_vec(j),n_vec(i));
    end
end

figure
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

% func = @(i,P,A,n) P*((i.*(1+i).^n)./((1+i).^n - 1)) - A;
% 
% fplot(@(i) func(i,P,A,n),[1e-3 1])
% grid on; hold on
% 
% i = fzero(@(i) func(i,P,A,n),0.01);

func = @(i) P*((i.*(1+i).^n)./((1+i).^n - 1)) - A;

fplot(func,[1e-3 1])
grid on; hold on

i = fzero(func,0.01);
end
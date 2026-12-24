%% ME 2004: Optimal Fin Spacing (Solution)
clear; clc; close all

%% b) Parameter Study
D = 1;                                          % Fin diameter [m]
H = 5:5:20;                                     % Fin heights [m]
Ra = linspace(300,10000);                       % Rayleigh numbers [ND]
Sopt_matrix = zeros(length(H),length(Ra));      % Sopt storage matrix

% Populate each entry of Sopt_matrix by calling the fin function. 
% Each row represents an H-value; each column represents a Ra value                                 
for j=1:length(Ra)
    for i=1:length(H)
        Sopt_matrix(i,j) = fin(D,H(i),Ra(j));
    end
end

figure
plot(Ra,Sopt_matrix,'o-','linewidth',2)
grid on; hold on
legend([repmat('$H/D=',length(H),1) num2str(H') repmat('$',length(H),1)],...
    'location','northeast','fontsize',14,'Interpreter','latex')

xlabel('Rayleigh Number','FontSize',18,'Interpreter','latex')
ylabel('$\left( \frac{S_{opt}}{D} \right)$','FontSize',18,'Interpreter','latex')
title('Optimal Fin Spacings','FontSize',18,'Interpreter','latex')
set(gca,'TickLabelInterpreter','latex')
set(gcf,'Position',[988 196 881 714])  

%% a) Function
function Sopt = fin(D,H,Ra)
% FIN: Computes the optimal spacing between horizontal pin fins.
% Inputs:
%   D:              Fin diameter [m] (scalar)
%   H:              Fin height [m] (scalar)
%   Ra:             Rayleigh Number [ND] (scalar)
% 
% Outputs:
%   Sopt:           Optimal fin spacing [m] (scalar)

func = @(S) S/D *(2 + S/D)/(1 + S/D)^(2/3) - 2.75*(H/D)^(1/3)*Ra^(-1/4);
Sopt_guess = D;     % Use the fin diameter as the initial guess
Sopt = fzero(func,Sopt_guess);
end

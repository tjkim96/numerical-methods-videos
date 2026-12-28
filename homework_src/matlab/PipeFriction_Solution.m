%% Pipe Friction Factor
% Problem: Solve the Colebrook equation for the Darcy friction factor and draw a Moody-style chart.
% Solution: Write the equation as g(f) = 0, solve it with fzero(), and sweep Re and e/D.
% Authored by Jaisohn Kim | https://tjkim96.github.io/numerical-methods-videos/
% Copyright (c) 2026 Jaisohn Kim. Keep this header in all copies and modified versions.
clear; clc; close all

%% a) Why f Cannot Be Isolated
% f appears both inside and outside of the logarithm, so no amount of algebra
% leaves f alone on one side. A root finding method is needed.

%% b) Single case
f = colebrook(1e5,0.001);               % Re = 1e5, e/D = 0.001
fprintf('f = %.5f\n',f)

%% c) Plot
% logspace() takes exponents, so log10(4000) starts the vector at 4000 and 8 ends it at 1e8.
% The points are evenly spaced on a logarithmic axis.
Re = logspace(log10(4000),8,100);
rr = [0 1e-4 1e-3 1e-2];                % Relative roughnesses e/D
fv = zeros(length(rr),length(Re));      % One row per roughness, one column per Reynolds number
for i = 1:length(rr)
    % fzero() finds one root at a time, so loop over the Reynolds numbers
    for j = 1:length(Re)
        fv(i,j) = colebrook(Re(j),rr(i));
    end
end
figure; loglog(Re,fv,'LineWidth',1.5); grid on      % Draws one curve per row of fv
xlabel('Reynolds Number'); ylabel('Friction Factor')
title('Friction Factor for Turbulent Pipe Flow')
legend('e/D = 0','e/D = 0.0001','e/D = 0.001','e/D = 0.01')

%% d) Analysis
% The curves have the same shape as the turbulent region of a Moody chart.
% At large Re, the term with Re vanishes, so f in a rough pipe levels off at a
% constant that depends only on e/D. For a smooth pipe, f keeps decreasing.

%% Function
function f = colebrook(Re,rr)
% colebrook: Darcy friction factor for Reynolds number Re and relative
% roughness rr = e/D, found with fzero().

% Colebrook equation with every term moved to the left side
g = @(f) 1/sqrt(f) + 2*log10(rr/3.7 + 2.51/(Re*sqrt(f)));

% A two-element guess tells fzero() to search inside that interval. Friction
% factors for these conditions lie between 0.005 and 0.1.
f = fzero(g,[0.005 0.1]);
end

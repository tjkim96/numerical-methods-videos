%% Numerical Methods: Pipe Friction Factor (Solution)
clear; clc; close all

%% b) Single case
f = colebrook(1e5,0.001);
fprintf('f = %.5f\n',f)

%% c) Plot
Re = logspace(log10(4000),8,100);
figure; hold on
for rr = [0 1e-4 1e-3 1e-2]
    fv = zeros(size(Re));
    for i = 1:length(Re), fv(i) = colebrook(Re(i),rr); end
    plot(Re,fv,'LineWidth',1.5)
end
set(gca,'XScale','log','YScale','log'); grid on
xlabel('Reynolds Number'); ylabel('Friction Factor')
legend('e/D = 0','0.0001','0.001','0.01')

%% Function
function f = colebrook(Re,rr)
g = @(f) 1/sqrt(f) + 2*log10(rr/3.7 + 2.51/(Re*sqrt(f)));
f = fzero(g,[0.005 0.1]);
end

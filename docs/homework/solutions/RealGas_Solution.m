%% Numerical Methods: Real Gas Volume (Solution)
clear; clc; close all

R = 0.083145; a = 3.640; b = 0.04267;
T = 350;
vdw = @(v,P) (P + a./v.^2).*(v - b) - R*T;

%% a) One state
P = 40;
v = fzero(@(v) vdw(v,P),R*T/P);
fprintf('v = %.4f L/mol (ideal gas %.4f L/mol)\n',v,R*T/P)

%% b) Sweep
Pv = 1:100; vv = zeros(size(Pv));
for i = 1:length(Pv)
    vv(i) = fzero(@(v) vdw(v,Pv(i)),R*T/Pv(i));
end
vi = R*T./Pv;
semilogy(Pv,vv,Pv,vi,'--','LineWidth',1.5); grid on
xlabel('P (bar)'); ylabel('Molar Volume (L/mol)'); legend('van der Waals','Ideal gas')
fprintf('Percent difference at 100 bar: %.1f%%\n',abs(vi(end) - vv(end))/vv(end)*100)

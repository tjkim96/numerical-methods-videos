%% Numerical Methods: Diode Circuit (Solution)
clear; clc; close all

Vs = 5; R = 1000; Is = 1e-12; VT = 0.02585;
f = @(I) I*R + VT*log(I/Is + 1) - Vs;

%% a) Plot
fplot(f,[0 0.006]); grid on; yline(0); xlabel('I (A)'); ylabel('f(I) (V)')

%% b) Bisection
[I,n] = myBisection(f,0,Vs/R,1e-9);
fprintf('I = %.4f mA after %d iterations, diode voltage = %.4f V\n',1000*I,n,Vs - I*R)

%% c) Parameter study
Rv = 200:100:5000; Iv = zeros(size(Rv));
for i = 1:length(Rv)
    g = @(I) I*Rv(i) + VT*log(I/Is + 1) - Vs;
    Iv(i) = myBisection(g,0,Vs/Rv(i),1e-9);
end
figure; plot(Rv,1000*Iv,'LineWidth',2); grid on
xlabel('R (\Omega)'); ylabel('I (mA)')

%% Function
function [root,n] = myBisection(f,xl,xu,tol)
assert(f(xl)*f(xu) < 0,'The guesses must bracket a root')
n = 0; root = (xl + xu)/2;
while (xu - xl)/2 > tol
    if f(xl)*f(root) < 0, xu = root; else, xl = root; end
    root = (xl + xu)/2;
    n = n + 1;
end
end

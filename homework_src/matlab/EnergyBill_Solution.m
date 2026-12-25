%% Numerical Methods: Tiered Electricity Bill (Solution)
clear; clc; close all

g = 0:1:1500;

%% a) Loop
C1 = zeros(size(g));
for i = 1:length(g)
    if g(i) <= 500
        C1(i) = 12 + 0.11*g(i);
    elseif g(i) <= 1000
        C1(i) = 67 + 0.16*(g(i) - 500);
    else
        C1(i) = 147 + 0.22*(g(i) - 1000);
    end
end

%% b) Vectorized
C2 = 12 + 0.11*g + 0.05*(g - 500).*(g > 500) + 0.06*(g - 1000).*(g > 1000);

%% c) heaviside()
C3 = 12 + 0.11*g + 0.05*(g - 500).*heaviside(g - 500) ...
    + 0.06*(g - 1000).*heaviside(g - 1000);

%% d) Plot
plot(g,C1,'k-',g,C2,'r--',g,C3,'b:','LineWidth',2); grid on
xlabel('Energy Use (kWh)'); ylabel('Monthly Bill ($)')
legend('Loop','Vectorized','heaviside','Location','northwest')

%% e) Analysis
assert(max(abs(C1 - C2)) < 1e-9 && max(abs(C1 - C3)) < 1e-9)
bills = [C1(g == 320) C1(g == 750) C1(g == 1240)];
fprintf('Bills for 320, 750, 1240 kWh: $%.2f, $%.2f, $%.2f\n',bills)

%% Numeric Derivatives Function
function dydx = numericDerivatives(x,y)
% Inputs:
% x: Independent variable data [ND] (vector)
% y: Dependent variable data [ND] (vector)
%
% Output:
% dydx: Numeric estimate of dy/dx using all 3 schemes [ND] (vector)
h = x(2) - x(1); % Assumes constant step size (not always valid!!)
dydx = zeros(1,length(x)); % Preallocate dydx vector
% Forward difference @ first data point:
dydx(1) = (y(2)-y(1))/h;
% Backwards difference @ last data point:
dydx(end) = (y(end)-y(end-1))/h;
% Central difference @ interior data points:
for i=2:length(x)-1
dydx(i) = (y(i+1)-y(i-1))/(2*h); % 2h, not h!
end
end
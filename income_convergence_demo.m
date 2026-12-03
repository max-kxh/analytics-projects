% Standalone learning demo: fictional economies, not empirical observations.
initial_income = [10; 15; 20; 25; 30]; % thousands of currency units
years = 15;
target_growth = [5.5; 4.5; 4.4; 3.7; 3.9]; % percent per year
final_income = initial_income .* (1 + target_growth / 100).^years;
annual_growth = 100 * ((final_income ./ initial_income).^(1 / years) - 1);

X = [ones(size(initial_income)), initial_income];
coefficients = X \ annual_growth;
fitted = X * coefficients;
r_squared = 1 - sum((annual_growth - fitted).^2) ...
    / sum((annual_growth - mean(annual_growth)).^2);
assert(norm(coefficients - [6; -0.08], Inf) < 1e-10);
fprintf('Intercept: %.2f pp, slope: %.3f pp per thousand, R^2: %.3f\n', ...
    coefficients(1), coefficients(2), r_squared);

figure;
scatter(initial_income, annual_growth, 'filled'); hold on;
plot(initial_income, fitted, 'LineWidth', 1.5);
xlabel('Initial income (thousands of currency units)');
ylabel('Annualized growth (%)');
title('Income convergence: synthetic example');
legend('Fictional economies', 'OLS fit', 'Location', 'best'); grid on;

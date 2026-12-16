from statsmodels.stats.proportion import proportions_ztest

success = 150
total = 200
claimed_rate = 0.80

z_stat, p_value = proportions_ztest(
    success,
    total,
    value=claimed_rate
)

print("Z-statistic:", z_stat)
print("P-value:", p_value)
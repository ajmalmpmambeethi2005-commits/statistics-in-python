from scipy import stats

group_a = [80, 85, 90, 75, 88]
group_b = [70, 72, 78, 68, 75]

result = stats.ttest_ind(
    group_a,
    group_b,
    equal_var=False
)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)
from scipy import stats

class_A = [70, 75, 80, 72, 78, 74]
class_B = [65, 68, 70, 66, 72, 69]

result = stats.ttest_ind(
    class_A,
    class_B,
    equal_var=False
)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)
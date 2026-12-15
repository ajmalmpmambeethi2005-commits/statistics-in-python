import numpy as np
from scipy import stats

marks = np.array([72, 75, 68, 80, 74, 71, 69, 77, 73, 76])

# Hypothesized population mean
population_mean = 70

# Perform one-sample t-test
t_stat, p_value = stats.ttest_1samp(
    marks,
    population_mean,
    alternative="two-sided"
)

print("T-statistic:", t_stat)
print("P-value:", p_value)

alpha = 0.05

if p_value <= alpha:
    print("Reject the Null Hypothesis")
else:
    print("Fail to reject the Null Hypothesis")
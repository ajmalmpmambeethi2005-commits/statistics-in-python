
from scipy.stats import f_oneway

campaign_a = [100, 110, 120, 105, 115]
campaign_b = [130, 140, 135, 145, 150]
campaign_c = [90, 95, 100, 85, 105]

result = f_oneway(
    campaign_a,
    campaign_b,
    campaign_c
)

print("F-statistic:", result.statistic)
print("P-value:", result.pvalue)

if result.pvalue < 0.05:
    print("At least one group mean differs")
else:
    print("Insufficient evidence of a mean difference")

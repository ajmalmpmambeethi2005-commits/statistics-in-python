
from scipy.stats import geom

# Probability of success
p = 0.2

# First success on third trial
k = 3

# Probability
probability = geom.pmf(k, p)

# Expected number of trials
mean = 1 / p

# Variance
variance = (1 - p) / (p ** 2)

print("Probability:", probability)
print("Percentage:", probability * 100)
print("Expected Trials:", mean)
print("Variance:", variance)

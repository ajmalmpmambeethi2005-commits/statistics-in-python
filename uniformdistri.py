
import numpy as np
from scipy.stats import norm

# Normal distribution parameters
mean = 70
sd = 10

# Find probability below 80
probability = norm.cdf(80, loc=mean, scale=sd)

print("Probability:", probability)
print("Percentage:", probability * 100)

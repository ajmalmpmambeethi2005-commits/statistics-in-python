
import numpy as np
from scipy.stats import zscore

marks = np.array([50, 60, 70, 80, 90])

result = zscore(marks)

print(result)

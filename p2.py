import pandas as pd
import numpy as np
from scipy.stats import zscore

np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 100)})
data.loc[[5, 20, 33], 'A'] = [150, 160, 170]

# Compute Z-scores
data['Zscore_A'] = zscore(data['A'])

# Identify outliers (Z-score > 3 or < -3)
outliers = data[np.abs(data['Zscore_A']) > 3]
print("Outliers Detected using Z-Score:\n", outliers)

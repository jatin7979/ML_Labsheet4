import pandas as pd
import numpy as np

np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 100)})
data.loc[[5, 20, 33], 'A'] = [150, 160, 170]

# Remove outliers
Q1, Q3 = data['A'].quantile([0.25, 0.75])
IQR = Q3 - Q1
lower, upper = Q1 - 1.5*IQR, Q3 + 1.5*IQR
data_filtered = data[(data['A'] >= lower) & (data['A'] <= upper)]

print("Before Outlier Removal:\n", data.describe())
print("\nAfter Outlier Removal:\n", data_filtered.describe())

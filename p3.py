import pandas as pd
import numpy as np

def detect_outliers_iqr(df, column):
    Q1, Q3 = df[column].quantile([0.25, 0.75])
    IQR = Q3 - Q1
    lower, upper = Q1 - 1.5*IQR, Q3 + 1.5*IQR
    outliers = df[(df[column] < lower) | (df[column] > upper)]
    return outliers

# Example
np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 100)})
data.loc[[5, 20, 33], 'A'] = [150, 160, 170]

print("Outliers in 'A' using IQR:\n", detect_outliers_iqr(data, 'A'))

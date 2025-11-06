# Visualize data distribution before and after outlier removal using histograms
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create dataset
np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 100)})
data.loc[[5, 20, 33], 'A'] = [150, 160, 170]  # Add outliers

# Before removal
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
sns.histplot(data['A'], bins=20, kde=True, color='skyblue')
plt.title("Before Outlier Removal")

# Remove outliers using IQR
Q1, Q3 = data['A'].quantile([0.25, 0.75])
IQR = Q3 - Q1
lower, upper = Q1 - 1.5*IQR, Q3 + 1.5*IQR
filtered_data = data[(data['A'] >= lower) & (data['A'] <= upper)]

# After removal
plt.subplot(1,2,2)
sns.histplot(filtered_data['A'], bins=20, kde=True, color='lightgreen')
plt.title("After Outlier Removal")
plt.tight_layout()
plt.show()

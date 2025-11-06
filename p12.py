import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Create skewed data (right-skewed)
data = pd.DataFrame({'Income': np.random.exponential(scale=10000, size=200)})

# Log transform
data['Income_log'] = np.log1p(data['Income'])

# Compare distributions
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
sns.histplot(data['Income'], bins=30, kde=True, color='red')
plt.title("Before Log Transformation")

plt.subplot(1,2,2)
sns.histplot(data['Income_log'], bins=30, kde=True, color='green')
plt.title("After Log Transformation")
plt.tight_layout()
plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 100)})
data.loc[[5, 20, 33], 'A'] = [150, 160, 170]

# Apply log transformation
data['A_log'] = np.log1p(data['A'])  # log(1 + x)

# Compare histograms
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
sns.histplot(data['A'], bins=20, kde=True, color='orange')
plt.title("Original Data")

plt.subplot(1,2,2)
sns.histplot(data['A_log'], bins=20, kde=True, color='green')
plt.title("Log-Transformed Data")
plt.tight_layout()
plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import RobustScaler

np.random.seed(42)
data = pd.DataFrame({
    'A': np.random.normal(50, 10, 100),
    'B': np.random.normal(30, 5, 100)
})
data.loc[[5, 20, 33], 'A'] = [150, 160, 170]  # Add outliers

# Apply RobustScaler
scaler = RobustScaler()
data[['A_robust', 'B_robust']] = scaler.fit_transform(data[['A', 'B']])

# Compare visually
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
sns.histplot(data['A'], kde=True, color='red')
plt.title("Original A (with Outliers)")

plt.subplot(1,2,2)
sns.histplot(data['A_robust'], kde=True, color='green')
plt.title("Robust Scaled A (Outliers Reduced)")
plt.tight_layout()
plt.show()

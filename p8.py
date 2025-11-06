import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler, StandardScaler

np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 100)})

# MinMax scaling
mm = MinMaxScaler()
data['A_minmax'] = mm.fit_transform(data[['A']])

# Standard scaling
ss = StandardScaler()
data['A_std'] = ss.fit_transform(data[['A']])

# Compare
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
sns.histplot(data['A_minmax'], kde=True, color='purple')
plt.title("MinMax Scaled A")

plt.subplot(1,2,2)
sns.histplot(data['A_std'], kde=True, color='blue')
plt.title("Standard Scaled A")
plt.tight_layout()
plt.show()

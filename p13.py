import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import PowerTransformer

# Create skewed dataset
data = pd.DataFrame({'Value': np.random.exponential(scale=2, size=200)})

# Apply Power Transformation (Yeo-Johnson)
pt = PowerTransformer(method='yeo-johnson')
data['Value_transformed'] = pt.fit_transform(data[['Value']])

# Compare
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
sns.histplot(data['Value'], bins=30, kde=True, color='orange')
plt.title("Before Power Transformation")

plt.subplot(1,2,2)
sns.histplot(data['Value_transformed'], bins=30, kde=True, color='blue')
plt.title("After Power Transformation")
plt.tight_layout()
plt.show()

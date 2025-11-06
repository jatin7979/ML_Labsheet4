import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

np.random.seed(42)
data = pd.DataFrame({
    'A': np.random.normal(50, 10, 10),
    'B': np.random.normal(30, 5, 10)
})

scaler = StandardScaler()
scaled = scaler.fit_transform(data)

scaled_df = pd.DataFrame(scaled, columns=['A_scaled', 'B_scaled'])
print(scaled_df)

print("\nMean after scaling:", scaled_df.mean().values)
print("Std after scaling:", scaled_df.std().values)

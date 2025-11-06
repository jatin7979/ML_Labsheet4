import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

np.random.seed(42)
data = pd.DataFrame({
    'A': np.random.normal(50, 10, 10),
    'B': np.random.normal(30, 5, 10),
    'Category': ['X','Y','X','Z','X','Y','Y','Z','Z','X']
})

selected_cols = ['A', 'B']
scaler = MinMaxScaler()
scaled = pd.DataFrame(scaler.fit_transform(data[selected_cols]), columns=selected_cols)

# Merge with non-scaled columns
final_data = pd.concat([scaled, data[['Category']]], axis=1)
print(final_data)

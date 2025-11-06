import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

np.random.seed(42)
data = pd.DataFrame({'A': np.random.normal(50, 10, 10)})

scaler = MinMaxScaler()
data['A_Normalized'] = scaler.fit_transform(data[['A']])

print(data)

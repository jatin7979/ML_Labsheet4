import pandas as pd
import numpy as np

# Create a sample dataset
data = pd.DataFrame({'A': np.random.randint(10, 100, 10)})

# Manual normalization function
def manual_minmax(series):
    return (series - series.min()) / (series.max() - series.min())

# Apply normalization
data['A_normalized'] = manual_minmax(data['A'])
print(data)

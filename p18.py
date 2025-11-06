import pandas as pd
import numpy as np

data = pd.DataFrame({'Age': [5, 16, 22, 35, 48, 60, 75]})

# Bin age into groups
bins = [0, 12, 19, 35, 60, 100]
labels = ['Child', 'Teen', 'Young Adult', 'Adult', 'Senior']

data['Age_Group'] = pd.cut(data['Age'], bins=bins, labels=labels)
print(data)

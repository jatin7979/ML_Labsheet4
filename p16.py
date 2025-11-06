import pandas as pd

data = pd.DataFrame({
    'Color': ['Red', 'Blue', 'Green', 'Blue', 'Red']
})

# One-hot encode
data_encoded = pd.get_dummies(data, columns=['Color'], prefix='Color')
print(data_encoded)

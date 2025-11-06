import pandas as pd

data = pd.DataFrame({
    'Size': ['Small', 'Medium', 'Large', 'Medium', 'Small']
})

# Define order for ordinal data
order = {'Small': 1, 'Medium': 2, 'Large': 3}
data['Size_encoded'] = data['Size'].map(order)
print(data)

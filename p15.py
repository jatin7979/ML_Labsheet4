import pandas as pd
import numpy as np

data = pd.DataFrame({
    'Height_cm': np.random.randint(150, 190, 5),
    'Weight_kg': np.random.randint(50, 90, 5)
})

# Create derived features
data['BMI'] = data['Weight_kg'] / ((data['Height_cm']/100)**2)
data['HW_Product'] = data['Height_cm'] * data['Weight_kg']

print(data)

import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures

data = pd.DataFrame({
    'x1': [1, 2, 3, 4],
    'x2': [2, 3, 4, 5]
})

# Create polynomial and interaction terms (degree=2)
poly = PolynomialFeatures(degree=2, include_bias=False)
poly_features = poly.fit_transform(data)

poly_df = pd.DataFrame(poly_features, columns=poly.get_feature_names_out(['x1','x2']))
print(poly_df)

import pandas as pd
import numpy as np
from sklearn.datasets import load_boston
from sklearn.feature_selection import SelectKBest, f_regression

# Load sample dataset
boston = load_boston()
X = pd.DataFrame(boston.data, columns=boston.feature_names)
y = boston.target

# Select top 5 best features
selector = SelectKBest(score_func=f_regression, k=5)
X_new = selector.fit_transform(X, y)

# Display top 5 features
selected_features = X.columns[selector.get_support()]
print("Top 5 Selected Features:", selected_features.tolist())

import pandas as pd

# Sample data
data = pd.DataFrame({
    'Date': pd.date_range(start='2023-01-01', periods=5, freq='M')
})

# Extract date parts
data['Day'] = data['Date'].dt.day
data['Month'] = data['Date'].dt.month
data['Year'] = data['Date'].dt.year

print(data)

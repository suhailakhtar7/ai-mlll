# Practical 26: Min-Max scaling and Standardization
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"age": [18, 22, 25, 30, 45], "salary": [15000, 25000, 40000, 60000, 120000]})
print("Original:\n", df)
for name, scaler in [("Min-Max", MinMaxScaler()), ("Standardized", StandardScaler())]:
    out = pd.DataFrame(scaler.fit_transform(df), columns=df.columns)
    print(f"\n{name}:\n", out.round(3))

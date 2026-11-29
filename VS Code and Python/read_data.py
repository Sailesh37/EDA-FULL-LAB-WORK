import pandas as pd
file_path = "Electrical Data/MOSFET_ID_VDS.csv"
df = pd.read_csv(file_path)
print(df.head())
print(df.columns)
print(df.shape)
print(df.describe())

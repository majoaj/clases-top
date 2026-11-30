import pandas as pd

df = pd.read_csv(r"C:\Users\MAJO\Downloads\ventas_tienda_sucio.csv")


print(df.shape)

print(df.isna().sum())

print(df.duplicated().sum())

print(df["metodo_pago"].unique())
print(df["ciudad"].unique())



print(df.dtypes)
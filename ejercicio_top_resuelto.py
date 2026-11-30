#¿Cuánto se vendió por categoría, solo en pedidos entregados?
#¿Cuál es el valor promedio de un pedido entregado en cada canal?
#¿Qué categoría tiene mejor calificación promedio?
#¿Cuáles son los 3 productos con más unidades entregadas?
#¿Cuántos días tarda en promedio la entrega en cada ciudad?

import pandas as pd

df = pd.read_csv(r"C:\Users\MAJO\Downloads\pedidos_tienda_online_sucio.csv")


print(df.shape)

print(df.isna().sum())

print(df.duplicated().sum())

print(df["metodo_pago"].unique())
print(df["ciudad"].unique())
print(df["categoria"].unique())
print(df["canal"].unique())
print(df["producto"].unique())


print(df.dtypes)
import pandas as pd

df = pd.read_csv(r"C:\Users\MAJO\Downloads\ventas_tienda_sucio.csv")

df = df.drop_duplicates()

#print(df.duplicated().sum())

df = df.dropna(subset=["cantidad"])
df["ciudad"] = df["ciudad"].fillna("No hay datos")

#print(df.isna().sum())

df["ciudad"] = df["ciudad"].str.strip()
df["ciudad"] = df["ciudad"].replace({"bogota":"Bogotá"})
df["metodo_pago"] = df["metodo_pago"].replace({"efectivo":"Efectivo"})

#print(df["ciudad"].unique())
#print(df["metodo_pago"].unique())

df["cantidad"] = df["cantidad"].astype(int)
df["precio_unitario"] = df["precio_unitario"].str.replace("$","",regex=False).astype(float)
df["precio_unitario"] = df["precio_unitario"].astype(float)


df["total"]=df["cantidad"]*df["precio_unitario"]
categoria_total=df.groupby("categoria")["total"].sum()
print(categoria_total)

consolidado= df.groupby("ciudad")["total"].agg(["sum","mean","count"])
print(consolidado)

productos_mas_unidades=(df.groupby("producto")["cantidad"].sum().sort_values(ascending=False).head(3))
print(productos_mas_unidades)

#total promedio x venta con metodo de pago

metodo_pago_promedio= df.groupby("metodo_pago")["total"].mean()
print(metodo_pago_promedio.round(0))


#Hacer una funcion que limpie todos los datos y que me devuelva el df limpio



#¿Cuánto se vendió por categoría, solo en pedidos entregados?
#¿Cuál es el valor promedio de un pedido entregado en cada canal?
#¿Qué categoría tiene mejor calificación promedio?
#¿Cuáles son los 3 productos con más unidades entregadas?
#¿Cuántos días tarda en promedio la entrega en cada ciudad?

import pandas as pd

df = pd.read_csv(r"C:\Users\MAJO\Downloads\pedidos_tienda_online_sucio.csv")

#Borrar duplicados
df = df.drop_duplicates()

#Borrar filas malas
df = df.dropna(subset=["cantidad"])
df = df.dropna(subset=["descuento_pct"])
df = df.dropna(subset=["calificacion"])
df = df.dropna(subset=["dias_entrega"])


#Reemplazar errores de escritura
df["ciudad"] = df["ciudad"].str.strip()
df["metodo_pago"] = df["metodo_pago"].str.strip()
df["metodo_pago"] = df["metodo_pago"].str.lower()
df["ciudad"] = df["ciudad"].str.lower()
df["metodo_pago"] = df["metodo_pago"].replace({"contra entrega":"contraentrega"})
df["ciudad"] = df["ciudad"].replace({"medellin":"medellín"})
df["ciudad"] = df["ciudad"].replace({"bogota":"bogotá"})

#Corregir tipos de datos
df["cantidad"] = df["cantidad"].astype(int)
df["dias_entrega"] = df["dias_entrega"].astype(int)
df["calificacion"] = df["calificacion"].astype(int)
df["precio_unitario"] = df["precio_unitario"].str.replace("$","",regex=False).astype(float)
df["descuento_pct"] = df["descuento_pct"].str.replace("%","",regex=False).astype(float)
#Datos depurados


#Ejercicios
df["total"] = df["cantidad"] * df["precio_unitario"]
ventas_aprobadas = df[df["estado"] == "Entregado"]
categoria_total = ventas_aprobadas.groupby("categoria")["total"].sum()
print("Las ventas totales por cada categoría de pedidos entregados fueron de:")
print(categoria_total)


promedio_entrega= ventas_aprobadas.groupby("canal")["total"].mean()
print(f"El total de ventas promedio por canal fue de",promedio_entrega.round(0).sort_values(ascending=False))


calificacion_promedio= df.groupby("categoria")["calificacion"].mean()
print("La calificacion promedio de cada canal fue de: ",calificacion_promedio.round(1).sort_values(ascending=False))


productos_mas_unidades=(ventas_aprobadas.groupby("producto")["cantidad"].sum().sort_values(ascending=False).head(3))
print("El top 3 de productos con mas unidades entregadas fue de ",productos_mas_unidades)


dias_promedio= df.groupby("ciudad")["dias_entrega"].mean()
print("Los dias en promedio que tarda en entregar a cada ciudad es de: ",dias_promedio.round(1).sort_values(ascending=False))














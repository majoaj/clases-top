import pandas as pd

df = pd.read_csv(r"C:\Users\MAJO\Downloads\ventas_tienda_sucio.csv")

def limpiar_datos(df):
    df = df.drop_duplicates()
    print(df.isna().sum())

    for columna in df.columns:
        print(columna)
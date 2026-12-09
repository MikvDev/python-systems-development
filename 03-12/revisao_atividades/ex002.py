# Exiba somente produto e valor_total.
import pandas as pd


df = pd.read_csv("vendas.csv", encoding="utf-8")

df["valor_total"] = df["quantidade"] * df["preco_unitario"]


print(df[["produto","valor_total"]])

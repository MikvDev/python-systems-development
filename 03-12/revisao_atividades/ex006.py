# Salve as vendas com valor total superior a R$ 20 em vendas_acima_20.csv, sem exportar o índice.
import pandas as pd

df = pd.read_csv("vendas.csv",encoding="utf-8")

df["valor_total"] = df["quantidade"] * df["preco_unitario"]
filtro = df[df["valor_total"] > 20]


filtro.to_csv("vendas_acima_20.csv",index=False, encoding="utf-8-sig")


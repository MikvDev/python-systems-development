# Calcule o faturamento de cada categoria, incluindo Não informada.

import pandas as pd
df = pd.read_csv("vendas.csv", encoding="utf-8")


df["valor_total"] = df["quantidade"] * df["preco_unitario"]
df["categoria"] = df["categoria"].fillna("não informado")
faturamento_categoria = df.groupby("categoria")["valor_total"].sum()
print(faturamento_categoria)
# Mostre as três primeiras linhas, a quantidade de registros e os nomes das colunas. Quantos produtos diferentes existem?

import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")
print("\n------------- Primeiras 3 linhas ----------------")
print(df.head(3))
print("\nQuantidade de registros:",len(df))
print("\n------------- Colunas ---------------")
name_columns = df.columns
for column in name_columns:
    print(column)
print("------------- Produtos diferentes --------------")
print(df["produto"].nunique())


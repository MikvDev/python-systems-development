# Calcule o total de unidades por produto e ordene do maior para o menor. Qual produto lidera?
import pandas as pd

df = pd.read_csv("vendas.csv",encoding="utf-8")

total_por_produto = df.groupby("produto")["quantidade"].sum()

ranking = total_por_produto.sort_values(ascending=False)

print(ranking)
import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")

print("----------------- 3 Primeiras linhas -------------------")
print(df.head(4))
print("--------------------------------------------------------")



registro = df["produto"].count()

print("\nA quantidade de registros na coluna:", registro)
columns = df.columns
print("\nColunas:")
for i in columns:
    print (f"{i}")

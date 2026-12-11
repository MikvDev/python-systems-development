# Mostre os registros com valor total superior a R$ 20. Depois, filtre apenas os registros de caneta.
import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")

df["valor_total"] = df["quantidade"] * df["preco_unitario"]


above20 = df[df["valor_total"] > 20]
print("---------------------- Valores total > 20 -------------------")
print(above20)

print("---------------------- Apenas 2 colunas ---------------------")
print(above20[["produto", "valor_total"]])


print("--------------------------- Canetas -------------------------")
canetas = df[df["produto"] == "Caneta"]
print(canetas)
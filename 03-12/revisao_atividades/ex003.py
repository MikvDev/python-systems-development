# Mostre os registros com valor total superior a R$ 20. Depois, filtre apenas os registros de caneta.
import pandas as pd 

df = pd.read_csv("vendas.csv",encoding="utf-8")


df["valor_total"] = df["quantidade"] * df["preco_unitario"]
above20 = df[df["preco_unitario"] >= 20.00]

pen = df[
    (df["produto"] == "Caneta") &
    (df["valor_total"] >= 20.00) 
    ]
print("\n-------- Registros acima de R$20.00 -----------")
print(above20)
print("\n-------- Apenas canetas acima de R$20.00 -----------")
print(pen)
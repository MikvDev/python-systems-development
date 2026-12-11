import pandas as pd
dados = {
    "produto": ["Mangas", "Animes", "Livros"],
    "quantidade": [19,7,9]
}

# exemplo = pd.DataFrame(dados)
# # print(exemplo)
df = pd.read_csv("vendas.csv", encoding="utf-8") 
# # Mostra as 5 primeiras linhas do DataFrame
# print(df.head)
# # Mostra o número de linhas e colunas do DataFrame
# print(df.shape)
# # Mostra o nome das colunas do dataFrame
# print(df.columns)
# # tipos de dados e quantidade de valores preemnchidos, e quanto que ocupa de espaço
# df.info()

# # Resumo 
# print(df.describe())

# print(df["produto"])
# vendas_maiores = df[df["quantidade"] >= 5]
# print(vendas_maiores)
filtrar = df[(df["produto"] == "Caderno") & (df["quantidade"] >= 5)] 
print(filtrar)


print(df.isna().sum())


print(df[df["categoria"].isna()])

df["categoria"] = df["categoria"].fillna("Não informada")
print(df.isna().sum())

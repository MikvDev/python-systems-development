# Dia 07/12 - revisão dos conteudos da aula sobre pandas 
import pandas as pd


# criando dados de uma tabela 
dados = {
    "produtos": ["caderno", "lapis", "caneta"],
    "quantidade": [3,10,20],
    "preco":[20.00,6.00,7.00],
}



exemplo = pd.DataFrame(dados)
print(exemplo)
# lendo dados de um arquivo csv 
df = pd.read_csv("vendas.csv", encoding="utf-8")
# Podemos colocar mais parametros:
# -> "sep=;" * em alguns arquivos podem conter ; para separar colunas
# -> "decimal=," declaramas que o sinal para que usamos para valores deciamis é ,

print(df)
print(df.head()) # Mostra as primeiras 5 linhas da tabela 
print(df.shape) # Não precisa de () 
print(df.columns) # Não precisa de ()
df.info  # Não precisa de print, ele já mostra no terminal as informações. Aqui ele imprime o tipo do dado da coluna.
print(df.describe()) # resumo estatisitico das colunas



# Para imprimirmos valores de uma coluna que são unicos usamos

print(df["produto"].nunique())
print(df[["produto","categoria"]]) #df[[]] mostra mais de uma coluna
vendas_maiores = df[df["quantidade"] >= 5]
print(vendas_maiores)
print(df[df["produto"] == "Caderno"])

filtro = df[
    (df["categoria"] == "Escrita") & 
    (df["quantidade"] >= 5)
    ]
print(filtro)

df["categoria"] = df["categoria"].fillna("não informada")

print(df[df["categoria"] == "não informada"])

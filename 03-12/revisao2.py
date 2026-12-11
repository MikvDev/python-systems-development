# Revisão de pandas 

import pandas as pd 



dados = [    
    10,
    12,
    93,
    23,
    23,
    24
    ,4
    ,21
    ,4
]


# Criamos uma series para armazenar os dados da lista 

# pd.Series
# Uma series permite mais de um tipo de dado, mas ela converte tudo para apenas um tipo. 
sample = pd.Series(dados)
media_samples = sample.mean() # -> media 
variancia_samples = sample.var() # -> variancia
print(f"media: {media_samples},variancia: {variancia_samples}")
# int64

sumarry_sample = sample.describe()
print(sumarry_sample)

# Std -> desvio padrão 


# Para acessar o primeiro elemento usamos 0 e o ultimo usamos -1 em listas. A series é uma lista, mas  -1 para acessar o ultimo não funciona.
sample[0]


# -------- SORT --------------
# Podemos usar um metodo para ordenar dados numericos de uma series

ordenado_sample = sample.sort_values()
print(ordenado_sample)

# -------------- ILOC -------------------

# Para acessar o ultimo elemento com -1, usamso o iloc.

ordenado_sample.iloc[-1] # ->Com iloc agora vamos olhar para a posição do elemento, não mais para as chaves.

## Apenas 3 elementos -> Slice 

ordenado_sample.iloc[:3]

## DO ultimo elemento para o primeiro
ordenado_sample.iloc[::-1]
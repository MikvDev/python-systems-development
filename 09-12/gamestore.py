# Explorando e manipulando os dados
# Utilizando a lista de dicionários fornecida, realize as seguintes operações:

# Exiba a quantidade de registros existentes;
# Exiba o nome e o preço do primeiro jogo;
# Adicione um novo jogo de sua escolha à lista;
# Altere o preço do Minecraft para R$ 89,90;
# Crie uma nova lista contendo somente os nomes dos jogos cadastrados.
# Todas as alterações deverão ser realizadas através do código, sem modificar manualmente a lista fornecida.

# Utilize os dados atualizados nos próximos exercícios.




vendas = [    
    {"jogo": "Elden Ring", "categoria": "RPG", "quantidade": 5, "preco": 249.90},
    {"jogo": "Minecraft", "categoria": "Sandbox", "quantidade": 12, "preco": 99.90},
    {"jogo": "Resident Evil 4", "categoria": "Terror", "quantidade": 4, "preco": 199.90},
    {"jogo": "Baldur's Gate 3", "categoria": "RPG", "quantidade": 7, "preco": 199.90},
    {"jogo": "EA Sports FC", "categoria": "Esporte", "quantidade": 8, "preco": 299.90},
    {"jogo": "Terraria", "categoria": "Sandbox", "quantidade": 15, "preco": 29.90},
    {"jogo": "Dark Souls III", "categoria": "RPG", "quantidade": 3, "preco": 159.90},
    {"jogo": "Silent Hill 2", "categoria": "Terror", "quantidade": 6, "preco": 249.90},
    {"jogo": "Stardew Valley", "categoria": "Simulacao", "quantidade": 10, "preco": 24.90},
    {"jogo": "Cyberpunk 2077", "categoria": "RPG", "quantidade": 9, "preco": 199.90},
    {"jogo": "Forza Horizon 5", "categoria": "Corrida", "quantidade": 4, "preco": 249.90},
    {"jogo": "Hades", "categoria": "Roguelike", "quantidade": 11, "preco": 73.90}
]


print("Quantidade de regitros:", len(vendas))
print(f"1 - {vendas[0]['jogo']} | Preço: {vendas[0]['preco']}")
vendas.append({"jogo": "Dont Starve", "preco":"20.00"})
print(vendas)


for item in vendas:
    if item['jogo'] == "Minecraft":
        item['preco'] == 89.00
i = 0      
for item in vendas:
    i+=1 
    print(f"{i} - {item}")
    
    
new_games = []

for i in vendas:
    new_games.append(i['jogo'])
print("Jogos:", new_games)
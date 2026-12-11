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


rpg_games = []
games_below_100 = []
qtd_games_10 = []
games_180_RPG = []
for game in vendas:
    if game["categoria"] == "RPG":
        rpg_games.append(game)

for game in vendas:
    if game["preco"] <= 100:
        games_below_100.append(game)
        

for game in vendas:
    if game["quantidade"] >= 10:
        qtd_games_10.append(game)

for game in vendas:
    if game["categoria"] == "RPG" and game["preco"] >= 180.00:
        games_180_RPG.append(game)


print(rpg_games)
print(games_below_100)
print(qtd_games_10)
print(games_180_RPG)
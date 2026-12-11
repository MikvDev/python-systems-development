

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
games_unit = 0
for item in vendas:
    games_unit += item["quantidade"]
print("Total unidades vendidas:", games_unit)
avarage = games_unit / len(vendas)
print(f"Media de unidades vendidas: {avarage:.2f}")

for item in vendas:
    item["faturamento"] = round(item["quantidade"] * item["preco"], 2)
games_sold = 0
for item in vendas:
    games_sold += item["faturamento"] 
print("Total de faturamento: R$",games_sold)

avarage_invoicing = games_sold / len(vendas) if vendas else 0   
print(f"Media de faturamento: R$ {avarage_invoicing:.2f}")
game_initial = vendas[0]
for item in vendas:
    if item["quantidade"] >= game_initial["quantidade"]:
       game_initial = item

print("Maior quantidade de jogos vendidos:", game_initial['jogo'])



game_name_sold = vendas[0]

for item in vendas:
    if item["faturamento"] > game_name_sold["faturamento"]:
        game_name_sold = item
        
print("Jogo que gerou mais faturamento:", game_name_sold['jogo'])


relatorio = {
    "total_unidades": games_unit,
    "media_unidades": round(avarage, 2),
    "faturamento_total": round(games_sold, 2),
    "faturamento_medio": round(avarage_invoicing, 2),
    "jogo_mais_vendido": game_initial["jogo"],
    "jogo_maior_faturamento": game_name_sold["jogo"],
}


# O jogo mais vendido também foi o jogo que gerou maior faturamento? Por que esses resultados podem ser diferentes?
# Porque o valor do terraria é muitissimo menor do que o "EA Sports FC", Terraria custa R$ 29,30, enquanto o outro jogo custa R$ 299, poucas unidades vendas deste facilmente superariam o valor de muitas unidades vendidas de Terraria. 
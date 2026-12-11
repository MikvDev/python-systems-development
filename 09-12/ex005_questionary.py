import questionary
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


categorias = []
for item in vendas:
    if item["categoria"] not in categorias:
        categorias.append(item["categoria"])

for item in vendas:
    item["faturamento"] = round(item["quantidade"] * item["preco"], 2)
category_name = questionary.select(
    "Selecione qual categoria deseja:",
    choices=categorias
).ask()
if category_name is None:
    print("Seleção cancelada.")

else:
    i = 0
    units_of_games_sold = 0
    invoicing = 0
    exist = False
    for item in vendas:
        if item['categoria'].lower() == category_name.lower():
            exist = True
            i+=1
            print(f"\033[36m{i} - {item['jogo']} | R$ {item['preco']} | {item['categoria']} | quantidade: {item['quantidade']}\033[0m ")
            units_of_games_sold += item["quantidade"]
            invoicing += item["faturamento"]
        
    print("\nUnidades de jogos vendidos nessa categoria:", units_of_games_sold)
    print("Faturamento total desta categoria: R$ ", invoicing)



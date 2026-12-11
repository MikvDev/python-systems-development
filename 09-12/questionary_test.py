import questionary

categorias = ["RPG", "Sandbox", "Terror", "Esporte", "Simulacao", "Corrida", "Roguelike"]

escolhida = questionary.select(
    "Selecione uma categoria:",
    choices=categorias
).ask()

print("Categoria escolhida",escolhida)
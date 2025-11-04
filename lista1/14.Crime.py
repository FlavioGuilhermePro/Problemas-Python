perguntas = [
    "Telefonou para a vitima? (s/n): ",
    "Esteve no local do crime? (s/n): ",
    "Mora perto da vitima? (s/n): ",
    "Devia para a vitima? (s/n): ",
    "Ja trabalhou com a vitima? (s/n): "
]
respostas_positivas = 0

for p in perguntas:
    resposta = input(p).strip().upper()
    if resposta == 'S':
        respostas_positivas += 1

if respostas_positivas == 5:
    print("Assassino")
elif 3 <= respostas_positivas <= 4:
    print("Cumplice")
elif respostas_positivas == 2:
    print("Suspeita")
else:
    print("Inocente")
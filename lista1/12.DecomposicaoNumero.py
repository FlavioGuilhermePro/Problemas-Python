numero_dec = int(input("Digite um numero inteiro menor que 1000: "))
if 0 <= numero_dec < 1000:
    centenas = numero_dec // 100
    dezenas = (numero_dec % 100) // 10
    unidades = numero_dec % 10
    
    saida = []
    if centenas > 0: saida.append(f"{centenas} centenas")
    if dezenas > 0: saida.append(f"{dezenas} dezenas")
    if unidades > 0: saida.append(f"{unidades} unidades")
    
    print(f"{numero_dec} = {' e '.join(saida)}")
else:
    print("Numero fora do intervalo")
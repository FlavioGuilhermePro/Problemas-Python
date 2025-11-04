def gerar_tabuada():
    print("--- Gerador de Tabuada ---")
    
    while True:
        try:
            numero = int(input("Informe o número para a tabuada (entre 1 e 10): "))
            if 1 <= numero <= 10:
                break
            print("Número inválido. Deve ser um inteiro entre 1 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

    print(f"\nTabuada de {numero}:")

    for i in range(1, 11):
        resultado = numero * i
 
        print(f"{numero} x {i} = {resultado}")


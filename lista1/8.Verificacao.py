letra = input("Digite uma letra: ").strip().upper()
vogais = "AEIOU"

if len(letra) == 1 and letra.isalpha():
    if letra in vogais:
        print("Vogal")
    else:
        print("Consoante")
else:
    print("Invalida")
preco_original = float(input("Digite o preco original do produto: "))
percentual_desconto = float(input("Digite a porcentagem de desconto: "))

valor_desconto = preco_original * (percentual_desconto / 100)
preco_com_desconto = preco_original - valor_desconto

print(preco_original)
print(valor_desconto)
print(preco_com_desconto)
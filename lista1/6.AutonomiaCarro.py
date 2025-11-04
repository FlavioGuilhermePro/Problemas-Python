DINHEIRO_DISPONIVEL = float(input("Quanto de dinheiro voce tem: "))
PRECO_LITRO = 5.00
KM_POR_LITRO = 20

litros_comprados = DINHEIRO_DISPONIVEL / PRECO_LITRO
km_autonomia = litros_comprados * KM_POR_LITRO

print(litros_comprados)
print(km_autonomia)
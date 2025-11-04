litros = float(input("Litros vendidos: "))
tipo = input("Tipo de combustivel (A/G): ").strip().upper()

valor_bruto = 0.0
desconto_pct = 0.0

if tipo == 'A':
    PRECO = 1.90
    if litros <= 20:
        desconto_pct = 0.03
    else:
        desconto_pct = 0.05
elif tipo == 'G':
    PRECO = 2.50
    if litros <= 20:
        desconto_pct = 0.04
    else:
        desconto_pct = 0.06
else:
    PRECO = 0
    
if PRECO > 0:
    valor_bruto = litros * PRECO
    valor_desconto = valor_bruto * desconto_pct
    valor_a_pagar = valor_bruto - valor_desconto
    print(valor_a_pagar)
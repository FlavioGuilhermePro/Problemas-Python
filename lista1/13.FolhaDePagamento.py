valor_hora_folha = float(input("Valor da hora: "))
horas_mes_folha = float(input("Horas trabalhadas no mes: "))
salario_bruto = valor_hora_folha * horas_mes_folha

# IR
aliquota_ir = 0.0
if salario_bruto <= 1903.98:
    aliquota_ir = 0.0
elif salario_bruto <= 2826.65:
    aliquota_ir = 0.075
elif salario_bruto <= 3751.05:
    aliquota_ir = 0.15
elif salario_bruto <= 4664.68:
    aliquota_ir = 0.225
else:
    aliquota_ir = 0.275

desconto_ir = salario_bruto * aliquota_ir

# Sindicato (3%)
desconto_sindicato = salario_bruto * 0.03

# FGTS (11% - Nao descontado)
valor_fgts = salario_bruto * 0.11

# Salario Liquido
salario_liquido = salario_bruto - (desconto_ir + desconto_sindicato)

print(salario_bruto)
print(desconto_ir)
print(desconto_sindicato)
print(valor_fgts)
print(salario_liquido)
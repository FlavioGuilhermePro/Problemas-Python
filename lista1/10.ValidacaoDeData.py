data_str = input("Digite uma data (dd/mm/aaaa): ")
valida = True
try:
    d, m, a = map(int, data_str.split('/'))
    if not (1 <= m <= 12):
        valida = False
    
    dias_no_mes = 31
    if m in [4, 6, 9, 11]:
        dias_no_mes = 30
    elif m == 2:
        dias_no_mes = 29
        
    if not (1 <= d <= dias_no_mes):
        valida = False

except ValueError:
    valida = False
except:
    valida = False

print("Valida" if valida else "Invalida")
num_homens = int(input("Quantidade de homens: "))
num_mulheres = int(input("Quantidade de mulheres: "))
total_alunos = num_homens + num_mulheres
if total_alunos > 0:
    percentual_homens = (num_homens / total_alunos) * 100
    percentual_mulheres = (num_mulheres / total_alunos) * 100
    print(percentual_homens)
    print(percentual_mulheres)
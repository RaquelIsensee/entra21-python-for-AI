# Crie um algoritmo que receba valores aleatórios (numéricos), e ao final:
# A lista em ordem inversa ao que foi lançado
print('Faça a lista de números, digite "0" para sair')
aleatorio_numerico = []
aleatorio_numerico.append(int(input('Digite um número:')))

while aleatorio_numerico != 0:
    aleatorio = int(input('Digite um número:'))
    if aleatorio == 0:
        print('Lista finalizada')
        break
    else:
        aleatorio_numerico.append(aleatorio)
        print(aleatorio_numerico)

print(aleatorio_numerico[::-1])

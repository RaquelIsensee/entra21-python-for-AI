# numeros
print('Faça a lista de números, digite "0" para sair')
numeros = []
numeros.append(int(input('Digite um número:')))

while numeros != 0:
    num = int(input('Digite um número:'))
    if num == 0:
        print('Lista finalizada')
        break
    else:
        numeros.append(num)
        print(numeros)

numeros.sort()
print('números ordem crescente', numeros)

numeros.sort(reverse=True)
print('números ordem decrescente', numeros)

soma = sum(numeros)
print('A soma de todos os itens :', soma)

media = sum(numeros)/len(numeros)
print('A média de todos os itens :', media)

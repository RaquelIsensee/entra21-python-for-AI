# numeros = [9,8,16,15,4]

# for item in numeros:
#     print(item)

# lista = ['Jonas', True, 5.65, 10]
# print(lista)

# lista.append(50)
# print(lista)

numeros = [6,9,56,12,3]
novo_numero = int(input('Novo número: '))
numeros.append(novo_numero)
print(numeros)
numeros.pop()
print(numeros)

numeros.insert(3,15132)
print(numeros)

numeros.remove(56)
print(numeros)

numeros.sort(reverse=True)
print(numeros)

numeros.sort()
print(numeros)

numeros.append(5.6)
numeros.append(True)
print(numeros)

numeros.sort()
print(numeros)
# soma = 0
# for i in range(1,101):
#     soma = soma+i
# print(soma)

# for i in range(1,1000,75):
#     print(i)

# for i in range(10,5,-1):
#     print(i)

# nome= 'Raquel Silva'
# tam = len(nome)
# for i in range(tam -1, -1, -1):
#     print(nome[i])

# somanota = 0
# for i in range(4):
#     nota = float(input('Digite a nota'))
#     somanota = somanota + nota
# print( 'Soma das notas:', somanota)

soma = 0
media = 0
positivo = 0
negativo = 0
zero = 0
par = 0
impar = 0
menor = 0
maior = 0

for i in range(10):
    num = float(input('Digite o numero:'))
    soma = soma + num

    if i == 0:
        maior = num
        menor = num

    if num == 0:
        zero +=1

    elif num < 0:
        negativo += 1

    elif num > 0:
        positivo += 1

    if num % 2 == 0:
        par += 1
    else:
        impar += 1

    if num < menor:
        menor = num
    elif num > maior:
        maior= num

media = soma/10

print(
      'soma:',soma,
      ' média:',media,
      ' positivo:',positivo,
      ' negativo:',negativo,
      ' zero:',zero,
      ' par:',par,
      ' impar:',impar,
      ' maior:', maior,
      ' menor:', menor,
)




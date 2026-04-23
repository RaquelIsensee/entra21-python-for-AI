def mediana(numeros):
    meio = len(numeros)//2

    if len(numeros) % 2 != 0:
        return numeros[meio]
    return (numeros[meio] + numeros[meio -1])/2

lista = [3,6,9,18,26,48,95,100]
print(mediana(lista))

lista = [1,2,3,4,5]

def fatorial(numero):
    fatorial = 1
    for i in range(2,numero+1):
        fatorial *= i
    return fatorial

print(fatorial(6))

def equilatero(lado1, lado2, lado3):
    if  lado1 == lado2 and lado1 == lado3:
        return True
    else:
        return False

def triangulos(lado1, lado2, lado3):
    if lado1 <= 0 or lado2 <= 0 or lado3 <= 0:
        print('Não permite número negativo')
    elif lado1 == lado2 and lado1 == lado3:
        return 'Equilátero'
    elif lado1 > lado2 + lado3 or lado2 > lado1 + lado3 or lado3 > lado1 + lado2:
        return 'Não triangulo'
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        return 'Isóceles'
    else:
        return 'Escaleno'
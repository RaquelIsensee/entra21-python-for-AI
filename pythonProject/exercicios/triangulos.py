lado1 = int(input('Digite o lado 1: '))
lado2 = int(input('Digite o lado 2: '))
lado3 = int(input('Digite o lado 3: '))

if lado1 <= 0 or lado2<=0 or lado3<=0:
    print('Não permite número negativo')
elif lado1 == lado2 and lado1 == lado3:
    print('Equilátero')
elif lado1>lado2+lado3 or lado2>lado1+lado3 or lado3>lado1+lado2:
    print('Não triangulo')
elif lado1 == lado2 or lado1==lado3 or lado2==lado3:
    print('Isóceles')
else:
    print('Escaleno')
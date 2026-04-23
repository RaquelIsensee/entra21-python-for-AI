nmr = 0
soma1 = 0
soma2 = 0
digito_verificacor1 = 0
digito_verificador2 = 0
multiplicador = 11

cpf = input('Insira seu CPF')

for i in range(9):
    multiplicador -= 1
    nmr = int(cpf[i])
    soma1 = soma1 + nmr*(multiplicador)
digito_verificacor1 = 11 - (soma1 % 11)
multiplicador = 12

for i in range(10):
    multiplicador -= 1
    nmr = int(cpf[i])
    soma2 = soma2 + nmr*(multiplicador)
digito_verificador2 = 11 - (soma2 % 11)

if digito_verificacor1 > 9:
    digito_verificacor1 = 0

if digito_verificador2 > 9:
    digito_verificador2 = 0

if digito_verificacor1 == int(cpf[-2]) and  digito_verificador2 == int(cpf[-1]):
    print('CPF VALIDO')
else:
    print('INVALIDO')


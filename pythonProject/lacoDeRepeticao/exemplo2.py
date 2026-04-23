# cpf='08265478925'
#
# for digito in cpf:
#     print(digito)
#
# nome='jonas'
# for letra in nome[::-1]:
#     print(letra)

texto= 'seco de raiva coloco no colo caviar e doces'
texto=texto.replace(' ', '')
contrario=''

if texto.upper() == texto[::-1].upper():
    print('palindromo')
else:
    print('não palindromo')
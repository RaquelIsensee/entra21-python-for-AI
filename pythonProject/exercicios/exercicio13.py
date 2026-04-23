nome = input('Digite seu nome: ')

primeira = nome[0]
ultima = nome[len(nome) -1]

print(primeira, ultima)

if primeira.upper() == ultima.upper():
    print('mensagem bonitinha')
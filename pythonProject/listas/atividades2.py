
print('Faça a lista de nomes, digite "sair" para sair')
nomes = []
nome = input('Digite um nome:')
nomes.append(nome)

while nome.lower() != "sair":
    nome = input('Digite um nome:')
    if  nome.lower() == "sair":
        print('Lista finalizada')
        break
    else:
        nomes.append(nome)
        print(nomes)

nomes.sort()
print('A lista em ordem crescente', nomes)

nomes.sort(reverse=True)
print('A lista em ordem decrescente', nomes)

print('O total de nomes cadastrados',len(nomes))

print("Quantos ‘Carlos’ existem na lista",nomes.count('carlos'))


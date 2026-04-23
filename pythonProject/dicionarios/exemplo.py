# dicionários em python
# estrutura de dados CHAVE-VALOR
dicionario = {
    'nome':'Jonas',
    'idade': 34,
    'sexo':'Masculino',
    'profissão': 'Professor',
}
print(dicionario['idade'])

dicionario['cpf'] = '314.658.987-74'

print(dicionario)

# exibir apenas as chaves
for conteudo in dicionario.keys():
    print(conteudo)

# exibir valores
for conteudo in dicionario.values():
    print(conteudo)

# exibir todo o conteúdo
for chave, valor in dicionario.items():
    print(f'{chave}-----{valor}')

print(dicionario)

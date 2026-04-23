from datetime import datetime

estoque = '''
                                                                      
                                                                      
                       ██                                             
  ▄████▄   ▄▄█████▄  ███████    ▄████▄    ▄███▄██  ██    ██   ▄████▄  
 ██▄▄▄▄██  ██▄▄▄▄ ▀    ██      ██▀  ▀██  ██▀  ▀██  ██    ██  ██▄▄▄▄██ 
 ██▀▀▀▀▀▀   ▀▀▀▀██▄    ██      ██    ██  ██    ██  ██    ██  ██▀▀▀▀▀▀ 
 ▀██▄▄▄▄█  █▄▄▄▄▄██    ██▄▄▄   ▀██▄▄██▀  ▀██▄▄███  ██▄▄▄███  ▀██▄▄▄▄█ 
   ▀▀▀▀▀    ▀▀▀▀▀▀      ▀▀▀▀     ▀▀▀▀      ▀▀▀ ██   ▀▀▀▀ ▀▀    ▀▀▀▀▀  
                                               ██                     
                                                                        
'''
menu = '''
[1] Lançar entrada
[2] Lançar saída 
[3] Consultar saldo 
[4] Consultar movimentações 
[5] Sair
'''
materiais = {
    '100': {'descricao': 'Prego pequeno',  'qtd':  100, 'valor total': 50.0},
    '200': {'descricao': 'Prego médio', 'qtd': 120, 'valor total': 60.0},
    '210': {'descricao': 'Prego gigante', 'qtd': 30, 'valor total': 10.0}
}
movimentacoes = [{'tipo_mov': 'entrada', 'codigo': '100', 'qtd': 30, 'data':'2026-04-22', 'responsavel':'jonas'}]
print(estoque)
print(menu)

while True:
    print(menu)
    opcao = input('Opção:')

    if opcao == '1':
        codigo = input('Código: ')
        quantidade = int(input('Quantidade: '))
        responsavel = input('Responsável: ')
        movimentacoes.append({'tipo_mov': 'entrada', 'codigo': codigo, 'qtd': quantidade, 'data': datetime.now().strftime("%Y-%m-%d %H:%M"), 'responsavel':responsavel})
        materiais[codigo]['qtd'] += quantidade
        # TODO: adicionar funcionalidade de aumentar valor do estoque
        pass
    if opcao == '2':
        codigo = input('Código:')
        quantidade= int(input('Quantidade:'))

        if materiais[codigo]["qtd"] >= quantidade:
            responsavel = input('Responsável:')
            movimentacao = {'tipo_mov': 'saida', 'codigo': codigo,
                            'qtd': quantidade, 'data': '2026-04-22', 'resposavel': responsavel}
            movimentacoes.append(movimentacao)
            materiais[codigo]["qtd"] -= quantidade
        else:
            print('A quantidade solicitada é superior a quantidade disponível em estoque')
        pass
    if opcao == '3':
        for chave, valor in materiais.items():
         print(f"código: {chave} descrição: {valor['descricao']}  Quantidade: {valor['qtd']} Valor: {valor['valor total']}")
    if opcao == '4':
        # todo: adicionar funcionalidade de filtrar material para consultar movimentos caso escolha filtrar o material deve trazer juntos das movimentacoes o saldo final
        print('-'*50)
        print('Movimentações'.center(50))
        print('-'*50)
        for movimento in movimentacoes:
            print(f'{movimento["tipo_mov"]} código: {movimento["codigo"]} \n'
                  f'Quantidade: {movimento["qtd"]} Data: {movimento["data"]} Responsável: {movimento["responsavel"]}')
            print('-'*50)
        pass
    elif opcao == '5':
        break
nota_fiscal = {
    'numero': '123456',
    'data_emissao': '2026-04-22',
    'emitente': 'Proway',
    'destinatario': 'Blusoft',
    'items': [
        {
            'nome': 'curso Python',
            'qtd_alunos': 24,
            'valor_unitario': 8000,
             'valor_total': 192000
         },
        {
            'nome': 'Curso IA',
            'qtd_alunos': 25,
            'valor_unitario': 8000,
            'valor_total': 20000
        }
    ]
}

# print(nota_fiscal['items'][0]['qtd_alunos'])

valor_nota_total = 0
for i in range(len(nota_fiscal['items'])):
    valor_nota_total += (nota_fiscal['items'][i]['valor_total'])
print(valor_nota_total)
idade = int(input('Idade: '))
tipo_sanguinio= input('Tipo sanguinio: ')
atividade = input('[1] DOAR [2] RETIRAR SANGUE')
estoque_o_positivo = 0
estoque_o_negativo = 0
estoque_a_positivo = 0
estoque_a_negativo = 0
estoque_b_positivo = 0
estoque_b_negativo = 0
estoque_ab_positivo = 0
estoque_ab_negativo = 0
estoque_total = 0

if atividade == '1' and idade<=65:
    if tipo_sanguinio == estoque_o_positivo:
        estoque_o_positivo+=1
    elif tipo_sanguinio == estoque_o_negativo:
        estoque_o_negativo+=1
    elif tipo_sanguinio == estoque_a_positivo:
        estoque_a_positivo+=1
    elif tipo_sanguinio == estoque_a_negativo:
        estoque_a_negativo+=1
    elif tipo_sanguinio == estoque_b_positivo:
        estoque_b_positivo+=1
    elif tipo_sanguinio == estoque_b_negativo:
        estoque_b_negativo+=1
    elif tipo_sanguinio == estoque_ab_positivo:
        estoque_ab_positivo+=1
    elif tipo_sanguinio == estoque_ab_negativo:
        estoque_ab_negativo+=1
    estoque_total=estoque_o_positivo + estoque_o_negativo + estoque_a_positivo + estoque_a_negativo + estoque_b_positivo + estoque_b_negativo + estoque_ab_positivo + estoque_ab_negativo
    print('Estoque total: ', estoque_total)
    
elif atividade== '2':
    quantidade= input('Qual quantidade? ')

    if tipo_sanguinio == estoque_o_positivo:
        estoque_o_positivo-=1
    elif tipo_sanguinio == estoque_o_negativo:
        estoque_o_negativo-=1
    elif tipo_sanguinio == estoque_a_positivo:
        estoque_a_positivo-=1
    elif tipo_sanguinio == estoque_a_negativo:
        estoque_a_negativo-=1
    elif tipo_sanguinio == estoque_b_positivo:
        estoque_b_positivo-=1
    elif tipo_sanguinio == estoque_b_negativo:
        estoque_b_negativo-=1
    elif tipo_sanguinio == estoque_ab_positivo:
        estoque_ab_positivo-=1
    elif tipo_sanguinio == estoque_ab_negativo:
        estoque_ab_negativo-=1
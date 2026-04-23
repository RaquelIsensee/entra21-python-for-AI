tabuleiro = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
icone = 'X'
jogo_ativo = True
jogada_efetivada = False

while jogo_ativo:
    for linha in tabuleiro:
        for item in linha:
            print(item, end= ' ')
        print()

    jogada = int(input('Qual sua jogada?'))

    for i in range(3):
        for j in range(3):
            if tabuleiro[i][j] == jogada:
                tabuleiro[i][j] = icone
                jogada_efetivada = True
                break
        if jogada_efetivada:
            break

    for i in range(3):
        if tabuleiro[i][0] == tabuleiro[i][1] == tabuleiro[i][2] or tabuleiro[0][i] == tabuleiro[1][i] == tabuleiro[2][i]:
            print('ACABOU')
            jogo_ativo = False
            break

    if  tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] or  tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0]:
            print('ACABOU')
            jogo_ativo = False
            break

    if not(jogo_ativo):
        break

    if jogada_efetivada:
        if icone == 'X':
            icone = 'O'
        else:
            icone = 'X'

    jogada_efetivada = False

for linha in tabuleiro:
    for item in linha:
        print(item, end=' ')
    print()
print(f'o vencedor é {icone}')
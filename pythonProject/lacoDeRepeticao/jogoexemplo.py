from random import randint

pontos_p1, pontos_pc = 20,20
vitorias_p1, vitorias_pc = 0,0

while True:
    jogada_p1 = int(input('Valor: '))
    jogada_pc = randint(1,pontos_pc)

    if pontos_p1 - jogada_p1 <0:
        print('Numero maior que a pontuação disponivel')
        continue
    print(f'Você jogou: {jogada_p1} e o pc jogou {jogada_pc}')

    if jogada_pc == jogada_p1:
        break
    elif jogada_p1 > jogada_pc:
        vitorias_p1+=1
        print('Vencedor da rodada p1')
    else:
        vitorias_pc+=1
        print('Vencedor da rodada pc')

    pontos_p1-= jogada_p1
    pontos_pc-= jogada_pc

    if pontos_p1 == 0 or pontos_pc == 0:
        vitorias_p1 += pontos_p1
        vitorias_pc += pontos_pc
        print('Jogo encerrado')
        break

print(f'Pontos P1 {vitorias_p1}')
print(f'Pontos PC {vitorias_pc}')
if vitorias_p1 > vitorias_pc:
    print('Vitória P1')
elif vitorias_pc > vitorias_p1:
    print('Vitória PC')
else:
    print('Empate')
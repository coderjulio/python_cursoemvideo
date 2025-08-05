
jogo = [1, 2, 3]

j1 = int(input('''Jogador 1 - Escolha uma das opções:
                        [1] Pedra
                        [2] Papel
                        [3] Tesoura
                    ---> '''))
j2 = int(input('''Jogador 2 - Escolha uma das opções:
                        [1] Pedra
                        [2] Papel
                        [3] Tesoura
                    ---> '''))

if j1 and j2 not in jogo:
    print('Uma ou ambas as opções inválidas')
else:
    if (j1==1 and j2==2) or (j1==2 and j2==3) or (j1==3 and j2==1):
        print('Jogador 2 venceu!')
    elif j1==j2:
        print('Empate!')
    else:
        print('Jogador 1 venceu!')
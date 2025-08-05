

c = int(input('Quantas colunas vai ter a matriz? '))
l = int(input('Quantas linhas vai ter a matriz? '))

matriz = []

for i in range(0, l):
    linha = []
    for j in range(0, c):
        e = int(input(f'Digite o valor da posição [{i}, {j}]: '))
        linha.append(e)
    matriz.append(linha)

for i in range(0, l):
    for j in range(0, c):
        print(f'[{matriz[i][j]:^5}]', end='')
    print()
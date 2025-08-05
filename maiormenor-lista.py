

listanum = []
maior = 0; menor = 0

for x in range(0, 5):
    listanum.append(int(input('Digite um número: ')))
    if x==0:
        maior = menor = listanum[x]
    else:
        if listanum[x] > maior:
            maior = listanum[x]
        if listanum[x] < menor:
            menor = listanum[x]


print(f'O maior valor é {maior} na(s) posição(ões) ', end='')
for i, valor in enumerate(listanum):
    if valor==maior:
        print(f'{i}', end=' ')
print()
print(f'O menor valor é {menor} na(s) posição(ões) ', end='')
for i, valor in enumerate(listanum):
    if valor==menor:
            print(f'{i}', end=' ')
print()
from random import randint

def randomSum(a, b, c):
    soma=0
    for i in range(a):
        n = randint(b, c)
        print(f'{n}', end=' ')
        soma += n
    print()
    # print(f'SOMA = {soma}')
    return soma


qt = int(input('Quantos números seão sorteados? '))
i = int(input('De onde: '))
f = int(input('Até onde: '))
# randomSum(qt, i, f)
r = randomSum(qt, i, f)
print(f'SOMA = {r}')



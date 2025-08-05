
extenso = ('zero', 'um', 'dois', 'três', 'questro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez')
while True:
    while True:
        num = int(input('Digite um número entre 0 e 10: '))
        if 0<=num<=10:
            break
        print('Tente novamente.', end=' ')

    print(f"Você digitou '{extenso[num]}'")
    sair = str(input('Se qiser continuar, digite [s]: ')).lower()[0]
    if sair=='s':
        break
    


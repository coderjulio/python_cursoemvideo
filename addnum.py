

lista = []; par = []; impar = []

while True:
    n = int(input('Digite um número: '))
    if n not in lista:
        lista.append(n)
        if n%2==0:
            par.append(n)
        else:
            impar.append(n)

    else:
        print('Valor já adicionado')
    r = str(input('Quer continuar [s][n]? '))
    while r not in'Ss''Nn':
        r = str(input('Quer continuar [s][n]? '))
    if r in 'Nn':
        break

print(f'Os números digitados foram {lista}')
print(f'Números pares {par}')
print(f'Numeros impares {impar}')
       
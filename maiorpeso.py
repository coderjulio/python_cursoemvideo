
galera = []
pessoa = []
maior = 0

while True:
    pessoa.append(str(input('Digite um nome: ')))
    pessoa.append(float(input('Digite o peso: ')))
    if len(pessoa)==0:
        maior = menor = pessoa[1]
    else:
        if pessoa[1] > maior:
                  maior = pessoa[1]
 
    galera.append(pessoa[:])
    pessoa.clear()

    r = str(input('Quer continuar [s][n]? '))
    while r not in'Ss''Nn':
        r = str(input('Quer continuar [s][n]? '))
    if r in 'Nn':
        break

print(f'Foram cadastradas {len(galera)} pessoas')
print(f'O maior peso foi de {maior}:  ', end='')
for p in galera:
     if p[1]==maior:
          print(f'{p[0]} ', end='')

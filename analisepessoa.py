
somaIdade=0; homem=0; mulher=0
nomeH=[]; nomeM=[]

n = int(input('Quantas pessoas? '))

for i in range(0, n):
    print(f'---{i+1}ª PESSOA---')
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    sexo = str(input('Sexo[m][f]: ')).lower()
    somaIdade+=idade
    if sexo=='m':
        homem+=1
        nomeH.append(nome)
    else:
        mulher+=1
        nomeM.append(nome)
    
mediaIdade = somaIdade/n
print(f'A média de idade do grupo é de {mediaIdade:.1f} anos')
print(f'Há {homem} homem(ns): ', end='')
for h in nomeH:
    print(h, end='; ')
print(f'Há {mulher} mulher(es): ', end='')
for m in nomeM:
    print(f'{m}; ', end='')

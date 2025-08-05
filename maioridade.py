
anoAtual = int(input('Qual o ano atual? '))
n = int(input('Quantas pessoas? '))
menor=0; maior=0

for i in range(0, n):
    anoNasce = int(input(f'Qual o ano de nascimento da {i+1}a pessoa? '))
    if anoAtual - anoNasce <= 18:
        menor+=1
    else:
        maior+=1

print(f'Há {menor} pessoa(s) menor(es) de idade e {maior} pessoa(s) maior(es) de idade')
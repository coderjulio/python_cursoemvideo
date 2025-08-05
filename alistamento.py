print('--Consulta alistamento--')
print('========================')
sexo = str(input('Qual se sexo |m||f|? '))
s = sexo.lower()

if sexo == 'm':
    ano = int(input('Em que ano você nasceu? '))
    anoAtual = int(input('Digite o ano atual: '))
    idade = anoAtual - ano


    if idade < 18:
        print(f'Em {anoAtual} você tem ou fará {idade} anos e falta(m) {18-idade} ano(s) para seu alistamento')
    elif idade == 18:
        print(f'Voce já tem ou fara {idade} anos este ano e portanto deve se alistar')
    else:
        print('Consulta inválida')
else:
    print('É preciso ser homem para se alistar')


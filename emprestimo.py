


imovel = float(input('Qual o valor do imóvel? $'))
salario = float(input('Qual sei salário? $'))
tempo = float(input('Em quantos anos vai pagar?  '))

prestacao = imovel / (tempo*12)
aprova = (salario*30) / 100

if prestacao <= aprova:
    print(f'O empréstimo foi aprovado! A prestação será de ${prestacao:.2f}/mês')
else:
    print('Empréstimo recusado')
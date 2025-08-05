

aluno = {}

aluno["nome"] = str(input('Qual o nome do aluno? '))
aluno["média"] = float(input('Qual a nota média ? '))

if aluno["média"] >= 7.0:
    aluno["status"] = 'Aprovado(a)'
elif 7.0 > aluno["média"] >= 5.0:
    aluno["status"] = 'Recuperação'
else:
    aluno["status"] = 'Reprovado(a)'

for key, value in aluno.items():
    print(f'{key} : {value}')


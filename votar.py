

def voto(ano):
    from datetime import date #import dentro da função economiza memória
    anoAtual = date.today().year
    idade = anoAtual-ano
    if 18 <= idade <= 65:
        return f'idade = {idade}: Voto obtigatório'
    elif 16<= idade < 18 or idade > 65:
        return f'Idade = {idade}: Voto facultativo'
    else:
        return f'idade = {idade}: Não vota'


nasce = int(input('Digite o ano de nascimento: '))
print(voto(nasce))
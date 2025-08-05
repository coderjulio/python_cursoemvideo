from random import choice

lista = []

n = int(input("Quantos nomes serão digitados? "))

for nome in range(0, n):
    nome = input("Digite um nome: ")
    lista.append(nome)

print(f'Escolhido(a): {choice(lista)}')


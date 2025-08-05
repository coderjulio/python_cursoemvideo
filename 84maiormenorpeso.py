

pessoas = []
temp = []
maior = menor = 0
while True:
    try:
        temp.append(str(input("Digite o nome: ")))
        temp.append(int(input("Digite o peso: ")))
        if len(pessoas) == 0:
            maior = menor = temp[1]
        if temp[1] > maior:
            maior = temp[1]
        pessoas.append(temp[:])
        temp.clear()

        opcao = str(input("Quer continuar?[s/n] ")).lower()
        while opcao not in "sn":
            opcao = str(input("Quer continuar?[s/n] ")).lower()
        if opcao == 'n':
            break
    except (ValueError):
        print("O valordigitado não é válido")


print("O maior peso foi de ")
for p in pessoas:
    if p[1] == maior:
        print(f'{p[0]} com {maior}kg')
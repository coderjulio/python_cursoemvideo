

numeros = []

while True:
    try:
        n = int(input("Digite um valor: "))
        if n in numeros:
            print("Este valor já está na lista")
        else:
            numeros.append(n)
        opcao = str(input("Quer continuar?[s/n] ")).lower()
        while opcao not in "sn":
            opcao = str(input("Quer continuar?[s/n] ")).lower()
        if opcao == 'n':
            break
    except (ValueError):
        print("O valordigitado não é válido")

numeros.sort()
print(f"A lista tem {len(numeros)} valores")
print(numeros)

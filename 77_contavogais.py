
lista = []

n = int(input("Quantas palavras vai digitar? "))

for p in range(n):
    palavra = str(input(f"Digite a {p+1}ª palavra: ")).lower()
    lista.append(palavra)

for palavra in lista:
    print()
    print(f"Na palvra {palavra.upper()} temos a(s) letra(s) ", end='')
    for letra in palavra:
        if letra in "aáãâàeéêiíoóõôuú":
            print(letra, end=' ')

            
           


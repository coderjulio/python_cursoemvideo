nome = str(input('Qual seu nome? ')).strip()
           
min = nome.lower()
max = nome.upper()
qt = len(nome) - nome.count(' ')

print(f"Seu nome minusculo: {min}")
print(f"Seu nome maiusculo: {max}")
print(f"Seu nome tem: {qt} letras")
           

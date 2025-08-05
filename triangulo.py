


l1 = float(input("Digite o comprimento do primeiro segimento: "))
l2 = float(input("Digite o comprimento do segundo segimento: "))
l3 = float(input("Digite o comprimento do terceiro segimento: "))

if l1 < l2+l3 and l2 < l1+l3 and l3 < l1+l2:
    print('É possível formar um triangulo')
    print(f'Seu perímetro é de {l1+l2+l3:.1f}')

    if l1 == l2 == l3:
        print('Equilatero')
    elif l1 != l2 != l3 != l1:
        print('Escaleno')
    else:
        print('Isósceles')
else:
    print('Não é possível formar um triangulo')


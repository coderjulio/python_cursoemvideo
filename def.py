

# def area(x, y):
#     a = x*y
#     print(f'O terreno tem {x}m x {y}m e sua área  é de {a:.2f}m²')


# base = float(input('Digite o comprimento em metros: '))
# h = float(input('Digite a alrgura em metros: '))

# area(base, h)


def escreva(msg):
    lineTam = '=' * len(msg)
    print(lineTam)
    print(msg)
    print(lineTam)


frase = str(input('Digite algo: '))
escreva(frase)
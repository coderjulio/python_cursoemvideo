
def leiaInt(msg):
    while True: 
        try:
            n = int(input(msg)) 
        except(TypeError, ValueError):
                print('Digite um número inteiro válido!')
                continue
        except KeyboardInterrupt:
                print('Nenhum valor digitadoo')
                return 0
        else:
            return n
        
def leiaFloat(msg):
    while True: 
        try:
            n = float(input(msg)) 
        except(TypeError, ValueError):
                print('Digite um número inteiro válido!')
                continue
        except KeyboardInterrupt:
                print('Nengum valor digitado')
                return 0
        else:
            return n
        


num1 = leiaInt('Digite um nº int.: ')
num2 = leiaFloat('Digite um nº real: ')

print(f'Os valores digitados foram {num1} e {num2}')



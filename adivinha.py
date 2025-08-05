
from random import randint

r = randint(0, 9)

num = int(input("Digite um numero de 0 a 9: "))
while  num != r:
    if num < r:
        num = int(input("É maior, tente novamente: "))
    elif num > r:
        num = int(input("É menor, tente novamente: "))

print("Acertou")
   

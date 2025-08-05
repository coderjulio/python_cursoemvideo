
from math import sin, cos, tan, radians 

angulo = float(input("Digite um angulo em graus: "))

sen = sin(radians(angulo))
cos = cos(radians(angulo))
tg = tan(radians(angulo))

print(f'O seno é {sen:.2f}, o cosseno é {cos:.2f} e a tangente é {tg:.2f}')

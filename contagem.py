from time import sleep

i = int(input('Início: ' ))
f = int(input('Fim: ' ))
r = int(input('Razão: ' ))

def contador(i, f, r):
    if f > i:
        c = i
        while c <= f:
            print(f'{c}', end=' ', flush=True)
            sleep(0.5)
            c+=r
    else:
        c = i
        while c >= f:
            print(f'{c}', end=' ', flush=True)
            sleep(0.5)
            c-=r
        
contador(i, f, r)
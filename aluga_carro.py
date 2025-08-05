dias = int(input("Qunatos dias de aluguel? "))
km = float(input("Quantos kms foram percorridos? "))

valor = (60*dias) + (0.15*km)

print(f'O valor doaluguel é de R$ {valor:.2f}')
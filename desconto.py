preco = float(input('Qual o preço do produto? '))
desconto = float(input('Qual o desconto a ser obtido no preço (%)? '))

promo = (preco*desconto)/100

print(f'O valor do produto com desconto é de ${preco - promo:.2f}')
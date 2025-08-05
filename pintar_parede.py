largura  = float(input('Digite a largurad da parede em m: '))
altura  = float(input('Digite a altura da parede em m: '))

area = largura * altura
pintar = area / 2
#1L pinta 2m²

print(f'A área da parede é de {area}m² e precisará de {pintar} litros de tinta para ser pintada')
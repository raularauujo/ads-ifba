"""
5. Sistema de entregas: Uma transportadora registrou o tempo (em minutos)
gasto para realizar cada entrega.
Mostre:
 entrega mais rápida;
 entrega mais demorada;
 tempo médio;
 quantidade de entregas acima do tempo médio.
"""

lista = []
minutos_totais = 0
contagem_media = 0
while True:
    entrada = float(input('VELOCIDADE DA ENTREGA (MIN): '))
    if entrada == 0:
        break
    lista.append(entrada)
    minutos_totais += entrada
media = minutos_totais / len(lista)
mais_demorada = max(lista)
mais_rapida = min(lista)

for j in range(len(lista)):
    if lista[j] > media:
        contagem_media += 1
print(f'\nEntrega mais demorada: {mais_demorada} minutos\n'
      f'Entrega mais rápida: {mais_rapida} minutos\n'
      f'Tempo médio de entrega: {media} minutos\n'
      f'{contagem_media} entregas acima do tempo médio ')
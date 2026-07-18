"""
1. Monitoramento de temperatura de um servidor: Um servidor registra sua
temperatura ao longo do dia.
O programa deverá:
 permitir ao usuário informar quantas medições serão realizadas;
 armazenar as temperaturas;
 informar:
o maior temperatura;
o menor temperatura;
o temperatura média.
"""

lista = []
quantidade_medicoes = int(input('QUantidade de variações de temperatura: '))

for i in range(quantidade_medicoes):
    temp = float(input('Informe a temperatura:'))
    lista.append(temp)
media = sum(lista) / len(lista)
print(f'\nMaior temperatura informada: {max(lista)}\n'
      f'Menor temperatura informada: {min(lista)}\n'
      f'Média de temperatura: {media:.2f}'
      )
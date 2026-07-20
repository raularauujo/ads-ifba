"""
6. Mini Dashboard: Uma empresa deseja visualizar rapidamente o
desempenho diário de vendas.
O programa deve:
 armazenar as vendas diárias;
 mostrar:
o total vendido;
o média;
o maior venda;
o dia da maior venda;
o quantidade de dias acima da média;
o percentual de dias acima da média.
"""

lista_vendas = []
faturamento_total = 0
contagem_media = 0
while True:
    entrada = float(input('Valor total da venda hoje (R$): '))  
    if entrada == 0:
        break 
    lista_vendas.append(entrada)
    faturamento_total += entrada
if len(lista_vendas) == 0:
    print('Nenhum valor inserido.')
    exit()
media = faturamento_total / len(lista_vendas)
maior_elemento = max(lista_vendas)

for j in range(len(lista_vendas)):
    if lista_vendas[j] > media:
        contagem_media += 1
pct_media = (contagem_media / len(lista_vendas)) * 100
print(f'\nFaturamento total: R${faturamento_total}\n'
      f'Média de vendas: R${media:.2f}\n'
      f'Maior venda: R${maior_elemento}\n'
      f'Dia da maior venda: {lista_vendas.index(maior_elemento)+1}\n'
      f'Dias acima da média: {contagem_media}\n'
      f'Dias acima da média (%): {pct_media:.2f}%')
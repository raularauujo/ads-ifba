"""
4. Dashboard de vendas: Uma empresa registrou as vendas dos últimos 30
dias.
Desenvolva um programa que informe:
 o dia de maior venda;
 o valor dessa venda;
 o faturamento total;
 quantos dias venderam acima da média.
"""

lista_vendas = []
faturamento_total = 0
contagem_media = 0
for i in range(30):
    entrada = float(input('Valor total da venda hoje (R$): '))
    lista_vendas.append(entrada)
    faturamento_total += entrada
media = faturamento_total / 30
maior_elemento = max(lista_vendas)

for j in range(len(lista_vendas)):
    if lista_vendas[j] > media:
        contagem_media += 1
print(f'\nDia de maior venda: {lista_vendas.index(maior_elemento)+1}\n'
      f'Valor dessa venda: {maior_elemento}\n'
      f'Faturamento total: {faturamento_total}\n'
      f'Dias acima da média: {contagem_media}')
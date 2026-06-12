"""
11. Uma grande companhia química paga seus vendedores por comissão. Os
vendedores recebem $200 por semana mais 9 por cento de suas vendas brutas
naquela semana. Por exemplo, um vendedor que vender $5000 em produtos
químicos recebe $650. Desenvolva um programa que receba as vendas brutas
de cada vendedor na última semana, calcule seu salário e o exiba. Processe um
vendedor de cada vez. Use a estrutura while.
"""

PCT_COMISSAO = 0.09
SEMANAL_FIXO = 200

while True:
    valor_vendas = float(input('\nEntre com o valor total de vendas(VALOR NEGATIVO para finalizar): '))
    if valor_vendas < 0:
        break
    valor_comissao = valor_vendas * PCT_COMISSAO
    salario = SEMANAL_FIXO + valor_comissao
    print(f'\nSalário: {salario:.2f}')
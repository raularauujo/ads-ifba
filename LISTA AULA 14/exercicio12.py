"""
12. Os juros simples de um empréstimo são calculados pela fórmula
𝑗𝑢𝑟𝑜𝑠 = 𝑐𝑎𝑝𝑖𝑡𝑎𝑙 ∗ 𝑡𝑎𝑥𝑎 ∗ 𝑑𝑖𝑎𝑠/365
a fórmula anterior admite que taxa é a taxa anual de juros. Desenvolva um
programa que receba os valores capital, taxa e dias de vários empréstimos
calcule os juros simples de cada empréstimo e os exiba.
"""

while True:
    valor_emprestimo = float(input('\nEntre com o valor do empréstimo(0 Para Finalizar): '))
    if valor_emprestimo == 0:
        break
    taxa_juros = float(input("\nEntre com a taxa de juros: "))
    periodo_emprestimo = int(input('Entre com o período do empréstimo (Dias): '))
    valor_juros = valor_emprestimo * (taxa_juros / 100) * periodo_emprestimo / 365

    print(f'\nO valor dos juros é de: R${valor_juros:.2f}')
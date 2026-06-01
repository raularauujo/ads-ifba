"""
5. Elabore um programa que calcule quantas notas de 50, 20, 10 e 1 são
necessárias para se pagar uma conta cujo valor é fornecido (considere apenas
valores inteiros). Faça as operações e mostre somente as categorias (tipos de
notas) que terão quantidade de cédulas maior que zero. 
"""

valor = int(input("Insira um valor: "))
qtd50 = valor//50
valor = valor % 50
if qtd50 > 0:
    print("{} nota(s) de R$50".format(qtd50))

qtd20 = valor//20
valor = valor % 20
if qtd20 > 0:
    print("{} nota(s) de R$20".format(qtd20))

qtd10 = valor//10
valor = valor % 10
if qtd10 > 0:
    print("{} nota(s) de R$10".format(qtd10))

qtd1 = valor//1
valor = valor % 1
if qtd1 > 0:
    print("{} nota(s) de R$1".format(qtd1))
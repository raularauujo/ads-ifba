"""
13. Dado um ano, informe se ele é ou não bissexto. Dica: um ano é bissexto se
é divisível por 4 mas não por 100.
"""

ano = int(input("Informe o ano a ser analisado: "))

if ano % 4 == 0 and ano % 100 != 0:
    print("Este ano é bissexto.")
else:
    print("Esse ano não é bissexto")
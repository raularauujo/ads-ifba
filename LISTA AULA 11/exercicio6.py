"""
Up Casa Balão
"""

print("Quantos balões levantam a casa de Carl?")

balao_peso = float(input("Da casa, cada balão levanta cerca de (em T): "))
peso_casa = float(input("Quantas toneladas a casa pesa?"))

levantar_casa = peso_casa/balao_peso

print("A quantidade necessária de balões para levantar a casa é de {:.2f}".format(levantar_casa))
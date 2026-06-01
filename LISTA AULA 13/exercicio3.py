"""
3. Escreva um programa que leia dois inteiros e então determine se o maior é
múltiplo do menor. 
"""

print("Informe dois números")

x = int(input("Número 1: "))
y = int(input("Número 2: "))
 
if x >= y:
    z = x % y
    if z == 0:
        print("Esses números são múltiplos.")
    else:
        print("Esses números não são múltiplos.")
else:
    z = y % x
    if z == 0:
        print("Esses números são múltiplos.")
    else:
        print("Esses números não são múltiplos")

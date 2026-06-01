"""
10. Escreva um programa que leia três inteiros (considere-os diferentes de
zero) e depois determine e imprima se eles podem ou não ser os lados de um
triângulo retângulo. Dica: Pitágoras. 
"""

a = int(input("Informe o primeiro cateto: "))
b = int(input("Informe o segundo cateto: "))
c = int(input("Informe a hipotenusa: "))

if a < b + c and b < a + c and c < a + b and a != 0 and b != 0 and c != 0:
    print("\nEssas medidas formam um triângulo!")
    if a**2 + b**2 == c**2:
        print("\nÉ um triângulo retângulo")
    else:
        print("\nNão é um triângulo retângulo")
else:
    print("\nEssas medidas não formam um triângulo!")
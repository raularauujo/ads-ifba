"""
6. Elabore um programa que receba três valores digitados A, B e C e informe se
estes podem ou não ser os lados de um triângulo. ABC é triângulo somente se
𝐴 < 𝐵 + 𝐶 E 𝐵 < 𝐴 + 𝐶 E 𝐶 < 𝐴 + 𝐵. 
"""

A = float(input("Digite o valor A: "))
B = float(input("Digite o valor B: "))
C = float(input("Digite o valor C: "))

if A < B + C and B < A + C and C < A + B:
    print("ABC é um triângulo")
else:
    print("ABC não é um triângulo")
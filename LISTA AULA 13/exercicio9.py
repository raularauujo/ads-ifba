"""
9. Escreva um programa que recebe a longitude dos três lados de um triângulo.
Verifique e imprima se é um triângulo ou não, QUANDO for triângulo, verifique
se é equilátero, isósceles ou escaleno.
"""
print("Um triângulo ABC com lados indefinidos.")

A = float(input("\nDigite o valor A: "))
B = float(input("\nDigite o valor B: "))
C = float(input("\nDigite o valor C: "))

abc_triangulo = False

if A < B + C and B < A + C and C < A + B:
    abc_triangulo = True
    print("\n\nABC é um triângulo")
    if A == B == C:
        print("Triângulo equilátero")
    elif A == B or A == C or B == C:
        print("Triângulo Isóceles")
    else:
        print("Triângulo Escaleno")
else:
    print("\nAs medidas não formam um triângulo")
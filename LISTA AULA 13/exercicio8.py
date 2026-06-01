"""
8. Idem ao exercício anterior, informe se for um triângulo equilátero. 
"""

abc_triangulo = False

print("Um triângulo ABC com lados indefinidos.")

A = float(input("\nDigite o valor A: "))
B = float(input("\nDigite o valor B: "))
C = float(input("\nDigite o valor C: "))

if A < B + C and B < A + C and C < A + B:
    abc_triangulo = True
    print("\nABC é um triângulo")
else:
    print("\nABC não é um triângulo")

if abc_triangulo == True:
    isoceles = A == B or A == C or B == C
    if isoceles:
        print("\nABC é um triângulo isósceles")
    else:
        print("\nABC não é isósceles")

if abc_triangulo == True:
    equilatero = A == B and A == C and B == C
    if equilatero:
        print("\nABC é um triângulo equilátero")
    else:
        print("\nABC não é equilátero")
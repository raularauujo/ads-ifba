"""
7. Escreva um programa que recebe a longitude dos três lados de um triângulo
e informa se o triângulo é isósceles. Considere que efetivamente os lados
formam um triângulo, ou use a validação do programa da questão 6.
"""
abc_triangulo = False

A = float(input("Digite o valor A: "))
B = float(input("Digite o valor B: "))
C = float(input("Digite o valor C: "))

if A < B + C and B < A + C and C < A + B:
    abc_triangulo = True
    print("ABC é um triângulo")
else:
    print("ABC não é um triângulo")

if abc_triangulo == True:
    isoceles = A == B or A == C or B == C
    if isoceles:
        print("ABC é um triângulo isósceles")
    else:
        print("ABC não é isósceles")

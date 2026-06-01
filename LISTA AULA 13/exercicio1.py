"""
1. Escreva um programa que receba dois números inteiros do usuário. Em
seguida, imprima o maior deles seguido da expressão “é maior”. Se os números
forem iguais, imprima a seguinte mensagem “estes numeros sao iguais”. Use
apenas a instrução de seleção simples (if). 
"""

print("Informe dois números a serem comparados")

x = int(input("Número 1: "))
y = int(input("Número 2: "))

if x > y:
    print("{} é maior.".format(x))
elif x < y:
    print("{} é maior.".format(y))
else:
    print("Esses números são iguais.")
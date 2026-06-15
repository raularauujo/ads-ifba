"""
6. Escreva um programa que calcule e imprima o produto dos inteiros ímpares
de 1 a 15. Use a abordagem de descobrir se um numero é ou não impar. Use a
estrutura for.
"""

produto = 1
for i in range(1, 16):
    if i % 2 != 0:
        produto *= i
print(
    f'Produto dos número ímpares de 1 a 15 é: {produto}'
    )
"""
5. Escreva um programa que calcule e imprima a soma dos inteiros pares de 2
a 30. Use a abordagem de descobrir se um numero é ou não par. Use a estrutura
for. 
"""

soma = 0
for i in range(2, 31):
    if i % 2 == 0:
        soma += i
print(
    f'Soma dos números pares de 2 a 30 é: {soma}'
    )
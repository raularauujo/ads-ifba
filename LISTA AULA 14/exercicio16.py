"""
16. Escreva um programa que receba um número inteiro n e imprima o valor
do n-ésimo termo da sequência de Fibonacci. Cada elemento dessa sequência
é a soma dos dois anteriores, sendo o primeiro elemento 0 e o segundo elemento
1. Sequência de Fibonacci
0; 1; 1; 2; 3; 5; 8; 13; 21; ∶::
Sugestão: Procure informação na internet sobre a Sequência de Fibonacci. Use
a estrutura for. 
"""

n = int(input('Valor: '))
a = 0
b = 1


for i in range(n - 1):
    a, b = b, a + b

print(f'O {n}º termo da sequência de Fibonacci é: {a}')
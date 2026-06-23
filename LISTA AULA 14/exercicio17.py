"""
17. Escreva um programa que leia um número inteiro positivo e imprima o
fatorial desse número (fatorial: produto de todos os números anteriores a ele - inclusive). 
Seu programa e confiável? Qual é o maior número para o qual ele
oferece um resultado correto? Explique o que acontece. Use a estrutura for. 
"""

numero = int(input('Digite um número inteiro positivo: '))

if numero < 0:
    print('Por favor, digite um número positivo.')
else:
    fatorial = 1
    
    for i in range(1, numero + 1):
        fatorial = fatorial * i
        
    print(f'O fatorial de {numero} é: {fatorial}')
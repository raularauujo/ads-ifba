"""
7. O processo de encontrar o maior número é usado frequentemente em
aplicações computacionais. Escreva um programa que receba 10 números,
determine o maior deles e o imprima. Sugestão: seu programa deve utilizar três 
variáveis: cont para contar até 10, num para receber cada número fornecido pelo
programa e maior para armazenar o maior número. Use a estrutura for. 
"""

num = 0
maior = 0

for cont in range(1, 11):
    print(f'\n[{cont}/10]')
    num = int(input('Informe um número: '))
    if cont == 1 or num > maior:
        maior = num
print(f'O maior número digitado foi: {maior}')
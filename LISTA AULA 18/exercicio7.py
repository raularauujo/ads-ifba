"""
7. Escreva um programa que receba uma listade de 10 inteiros via teclado,
em seguida o programa deve solicitar um número e informar se o número
também está na lista ou não (você tem uma função que faz isso, a função in).
Quando o número também estiver na lista, mostre quantas vezes ele ocorre na
lista (use o MÉTODO count)
"""

lista = []

for i in range(10):
    entrada = int(input(f'Número inteiro [{i+1}/10]: '))
    lista.append(entrada)
entrada_2 = int(input('\nInforme um número: '))

if entrada_2 in lista:
    print('Este número está na lista!')
    print(f'Ele aparece na lista {lista.count(entrada_2)} vez(es).')
else:
    print('O número não está na lista.')
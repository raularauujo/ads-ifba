"""
11. Escreva um programa que receba uma lista de 10 números inteiros via
teclado, em seguida o programa deve solicitar um número e informar se o
número também está na lista ou não. 
"""

vetor = []

for i in range(10):
    numero = int(input(f'Informe 10 números[{i+1}/10]: '))
    vetor.append(numero)
num_solicitacao = int(input(('Digite um número: ')))
if num_solicitacao in vetor:
    print('O número está na lista.')
else:
    print('O número não está na lista.')
"""
9. Escreva um programa que leia 10 números inteiros e calcule a soma dos
elementos de índice par e a multiplicação dos elementos que se encontram em
posições de índice ímpar. Informe os resultados do processamento. '
"""

vetor = []
soma = 0
mult = 1
for i in range(10):
    inteiro = int(input(f'Informe 10 números inteiros [{i+1}/10]: '))
    vetor.append(inteiro)
    if i % 2 == 0:
        soma += inteiro
    else:
        mult *= inteiro

print(f'\nA soma dos elementos em posições pares é: {soma}\n'
      f'A multiplicação dos elementos em posições ímpares é: {mult}')
    

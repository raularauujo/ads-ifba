"""
10. Escreva um programa que leia 10 números inteiros e calcule a quantidade
de números pares armazenados em índices ímpares e a quantidade de
números ímpares armazenados em índices pares. Informe os resultados do
processamento. 
"""

vetor = []
num_par = 0
num_imp = 0
for i in range(10):
    inteiro = int(input(f'Informe 10 números inteiros [{i}/10]:'))
    vetor.append(inteiro)
    if i % 2 == 0:
        if inteiro % 2 != 0:
            num_par += 1
    else:
        if inteiro % 2 == 0:
            num_imp += 1
print(f'\n{vetor}\n'
      f'Qtd Números pares em índices ímpares: {num_imp}\n'
      f'Qtd Números ímpares em índices pares: {num_par}')
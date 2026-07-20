"""
1. Escreva um programa leia do usuário uma matriz de inteiros 
com 3 linhas e 3 colunas e imprima a matriz na tela em forma de tabela.
"""

matriz = []

for linha in range(3):
    linha_atual = []
    for coluna in range(3):
        numero = int(input(f'Informe um número para a posição [{linha}][{coluna}]: '))
        linha_atual.append(numero)
    matriz.append(linha_atual)
print('\nMatriz em formato de tabela:')

for linha in matriz:
    for elemento in linha:
        print(f'{elemento}\t', end="")
    print()
"""
4. Escreva um programa que leia uma matriz de dimensão arbitrária (m linhas e n colunas)
e crie um vetor (m elementos) com cada elemento do vetor sendo a soma dos elementos 
de uma mesma linha da matriz.
"""


matriz = []
vetor_somas = []
print('Crie uma matriz de dimensão arbitrária\n')
qtd_linha = int(input("Informe a quantidade de linhas da matriz: "))
qtd_coluna = int(input('Informe a quantidade de colunas da matriz: '))

for linha in range(qtd_linha):
    linha_atual = []
    for coluna in range (qtd_coluna):
        numero = int(input(f'Informe um número para a posição [{linha}][{coluna}]'))
        linha_atual.append(numero)
    matriz.append(linha_atual)

for linha in matriz:
    soma_vetor = 0
    for coluna in linha:
        soma_vetor += coluna
    vetor_somas.append(soma_vetor)

print('\nMatriz digitada: ')

for linha in matriz:
    for elemento in linha:
        print(f'{elemento}\t', end="")
    print()

print(f'\nVetor com a soma de cada linha:\n'
      f'{vetor_somas}')
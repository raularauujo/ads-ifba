"""
5. Escreva um programa que leia uma matriz quadrada e informe se a matriz é diagonal dominante ou não. 
Uma matriz é diagonal dominante se o valor absoluto do elemento da diagonal é maior que a soma dos 
valores absolutos dos elementos restantes da mesma linha, isto é, |aii| >  com i ≠ j.
"""

matriz = []
dominante = True
print('Crie uma matriz quadrada.')

while True:
    qtd_linha = int(input("Informe a quantidade de linhas da matriz: "))
    qtd_coluna = int(input('Informe a quantidade de colunas da matriz: '))
    if qtd_linha == qtd_coluna:
        break
    else:
        print('\nA matriz precisa ser quadrada!')

for linha in range(qtd_linha):
    linha_atual = []
    for coluna in range (qtd_coluna):
        numero = int(input(f'Informe um número para a posição [{linha}][{coluna}]'))
        linha_atual.append(numero)
    matriz.append(linha_atual)

for linha in range(qtd_linha):
    soma_linha = 0
    elemento_diagonal = abs(matriz[linha][linha])
    for coluna in range(qtd_coluna):
        if linha != coluna:
            soma_linha += abs(matriz[linha][coluna])
    if elemento_diagonal <= soma_linha:
        dominante = False

if dominante == True:
    print('A matriz é diagonal dominante.')
else:
    print('A matriz não é diagonal dominante.')
"""
Construa um programa que receba uma matriz quadrada de dimensão arbitrária e
 classifique a matriz como SUPERIOR ou INFERIOR. Uma matriz é SUPERIOR se a 
 soma dos elementos acima da diagonal é maior ou igual a soma dos elementos 
 embaixo da diagonal; caso contrário diz-se que é uma matriz inferior.
 Veja exemplo na figura a seguir

 (Imagem)
"""

matriz = []
soma_superior = 0
soma_inferior = 0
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
    for coluna in range(qtd_coluna):
        if coluna > linha:
            soma_superior += matriz[linha][coluna]
        elif linha > coluna:
            soma_inferior += matriz[linha][coluna]
if soma_superior >= soma_inferior:
    print('A matriz é superior!')
else:
    print('A matriz é inferior!')


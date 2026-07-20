"""
3. Escreva um programa que leia uma matriz de "qualquer" dimensão, imprima a matriz na tela e, além disso informe:
a) se a matriz é quadrada;
b) se a matriz é diagonal;
c) se a matriz é simétrica1;
e) se é uma matriz cheia2.

Uma matriz é simétrica, se for quadrada, e para cada elemento que não pertence a diagonal se cumpre aij = aji.
Uma matriz diz-se cheia, se todos seus elementos forem diferentes de zero.
"""
quadrada = True
diagonal = True
simetrica = True
cheia = True

matriz = []
qtd_linha = int(input('Informe a quantidade de linhas da matriz: '))
qtd_coluna = int(input('Informe a quantidade de colunas da matriz: '))

if qtd_coluna != qtd_linha:
    quadrada = False
    diagonal = False
    simetrica = False

for linha in range(qtd_linha):
    linha_atual = []
    for coluna in range(qtd_coluna):
        numero = int(input(f'Informe um número para posição [{linha}][{coluna}]: '))
        linha_atual.append(numero)
    matriz.append(linha_atual)

print("\nMatriz digitada:")
for linha in matriz:
    for elemento in linha:
        print(f"{elemento}\t", end="")
    print()

for linha in matriz:
    for numero in linha:
        if numero == 0:
            cheia = False

if quadrada == True:
    for linha in range(qtd_linha):
        for coluna in range(qtd_coluna):
            if linha != coluna and matriz[linha][coluna] != 0:
                diagonal = False
            if matriz[linha][coluna] != matriz[coluna][linha]:
                simetrica = False
print(f"\nMatriz quadrada: {quadrada}\n")
print(f"Matriz diagonal: {diagonal}\n")
print(f"Matriz simétrica: {simetrica}\n")
print(f"Matriz cheia: {cheia}")
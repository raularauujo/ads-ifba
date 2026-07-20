"""
2. Escreva um programa leia uma matriz de inteiros com 3 linhas e 3 colunas e mostre:
a) o somatório dos elementos da matriz;
b) o maior e menor elemento da matriz;
c) a média dos elementos da matriz;
d) informe a quantidade de elementos não negativos.
"""

matriz = []
soma = 0
numeros_positivos = 0
for linha in range(3):
    linha_atual = []
    for coluna in range(3):
        numero = int(input(f'Informe um número para a posição [{linha}][{coluna}]: '))
        linha_atual.append(numero)
        maior = linha_atual[0]
        menor = linha_atual[0]
        soma += numero
        if numero >= 0:
            numeros_positivos += 1
    matriz.append(linha_atual)
maior = matriz[0][0]
menor = matriz[0][0]
for linha in matriz:
    for numero in linha:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
media = soma / 9

print(f'\na) {soma}\n'
      f'b) {maior} | {menor}\n'
      f'c) {media:.2f}\n'
      f'd) {numeros_positivos}')
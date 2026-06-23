"""
4. Escreva um programa que leia 10 números de ponto flutuante e informe:
a) a média dos elementos;
b) o maior e menor elemento;
c) a quantidade de elementos positivos e a quantidade de elementos
negativos. 
"""

num_positivo = 0
num_negativo = 0
lista = []

for i in range(10):
    num_float = float(input('Informe um número: '))
    lista.append(num_float)
    if num_float < 0:
        num_negativo += 1
    elif num_float > 0:
        num_positivo += 1
media = sum(lista)/10

print(f'\nA média dos números é de: {media:.2f}\n'
      f'O maior número é {max(lista)}\n'
      f'O menor número é {min(lista)}\n'
      f'Números positivos: {num_positivo}\n'
      f'Números negativos: {num_negativo}')
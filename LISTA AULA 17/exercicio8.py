"""
8. Desenvolva um programa que preencha um vetor de inteiros de tamanho 10
com dados do usuário, em seguida, seu programa deve mostrar o maior
elemento e em qual posição do vetor ele ocorre. 
"""

vetor = []

for i in range(10):
    inteiro = int(input('Número inteiro: '))
    vetor.append(inteiro)
num_maior = 0
for i in range(len(vetor)):
    if vetor[i] > vetor[num_maior]:
        num_maior = i

print(f'\nLista de números inteiros: \n{vetor}'
      f'\nMaior inteiro dentro da lista: \n{max(vetor)}'
      f'\nPosição na lista do maior inteiro: \n{num_maior+1}')
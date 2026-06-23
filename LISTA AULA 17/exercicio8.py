"""
8. Desenvolva um programa que preencha um vetor de inteiros de tamanho 10
com dados do usuário, em seguida, seu programa deve mostrar o maior
elemento e em qual posição do vetor ele ocorre. 
"""

vetor = []
num_maior = -1
inteiro = 0

for i in range(10):
    inteiro = int(input('Número inteiro: '))
    vetor.append(inteiro)

print(vetor)
"""
6. Escreva um programa que leia um vetor G de 10 elementos caractere que
representa o gabarito de uma prova. A seguir, para cada um dos 10 alunos de
uma turma, leia o vetor de respostas (R) do aluno e conte o número de acertos.
Mostre o nº de acertos do aluno e uma mensagem APROVADO se a nota for
maior ou igual a 6; e mostre uma mensagem de REPROVADO, caso contrário.
Cada questão correta vale 1 ponto. 
"""

G_vetor = ['B', 'D', 'A', 'E', 'A', 'A', 'D', 'C', 'E', 'B']
acerto = 0

for i in range(10):
    nome_aluno = input('NOME DO ALUNO: ')
    for j in range(10):
        resposta = input(f'ALTERNATIVA MARCADA [{j+1}/10]: ').upper()
        if resposta == G_vetor[j]:
            acerto += 1
    print(f'O aluno {nome_aluno} tirou {acerto}/10.')
    if acerto >= 6:
        print('APROVADO!')
    else:
        print('REPROVADO.')
    acerto = 0
"""
1. Desenvolva um programa que preencha um vetor de inteiros de tamanho 10
com dados do usuário, em seguida, seu programa deve mostrar os dados na
tela.
"""
vetores = []
for i in range(10):
    vetor = int(input(f'Informe um número [{i+1}/10]: '))
    vetores.append(vetor)
print(vetores)
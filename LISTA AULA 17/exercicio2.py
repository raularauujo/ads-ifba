"""
2. Reformule o programa da questão anterior para que seja exibido, além dos
elementos do vetor, a soma dos seus elementos.
"""

vetores = []
soma_vetores = 0
for i in range(10):
    vetor = int(input(f'Informe um número [{i+1}/10]: '))
    vetores.append(vetor)
    soma_vetores += vetores[i]
print(vetores)
print(soma_vetores)
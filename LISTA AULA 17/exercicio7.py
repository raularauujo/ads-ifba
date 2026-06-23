"""
7. Construa um programa que leia dois números inteiros a e b, um vetor de
tamanho n e exiba como resposta a contagem de quantos elementos do vetor
estão no intervalo fechado [a; b]. 
"""

intervalo_a = int(input('Informe um número inteiro: '))
intervalo_b = int(input('Informe outro número inteiro: '))
tam_vetor = int(input('Informe o tamanho do vetor: '))
N_vetor = []
contagem = 0

for i in range(tam_vetor):
    num_vetor = int(input('NÚMERO INTERVALO [a; b]: '))
    N_vetor.append(num_vetor)
for j in range(tam_vetor):
    if N_vetor[j] >= intervalo_a and N_vetor[j] <= intervalo_b:
        contagem += 1

print(f'{contagem} números estão dentro do intervalo [a; b].')

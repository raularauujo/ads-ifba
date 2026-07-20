"""
9. Escreva um programa que leia três vetores do mesmo tamanho (N) e:
a) calcule a norma de cada um dos vetores, informe qual vetor tem a maior
norma L (use a função sum como ferramenta de apoio);
"""

lista_1 = []
lista_2 = []
lista_3 = []

tamanho_l = int(input('Tamanho das listas: '))

for i in range(tamanho_l):
    entrada = int(input(f'LISTA 1 [{i+1}/{tamanho_l}] Informe um número: '))
    lista_1.append(entrada)

for i in range(tamanho_l):
    entrada = int(input(f'LISTA 2 [{i+1}/{tamanho_l}] Informe um número: '))
    lista_2.append(entrada)

for i in range(tamanho_l):
    entrada = int(input(f'LISTA 3 [{i+1}/{tamanho_l}] Informe um número: '))
    lista_3.append(entrada)

norma_1 = sum([x**2 for x in lista_1]) ** 0.5
norma_2 = sum([x**2 for x in lista_2]) ** 0.5
norma_3 = sum([x**2 for x in lista_3]) ** 0.5

print(f'\nNorma do Vetor 1: {norma_1:.2f}')
print(f'Norma do Vetor 2: {norma_2:.2f}')
print(f'Norma do Vetor 3: {norma_3:.2f}\n')

if norma_1 >= norma_2 and norma_1 >= norma_3:
    print('A lista 1 tem a maior norma L')
elif norma_2 >= norma_1 and norma_2 >= norma_3:
    print('A lista 2 tem a maior norma L')
else:
    print('A lista 3 tem a maior norma L')
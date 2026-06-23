"""
3. Reformule o programa da questão 1 para que seja preenchido um vetor de
tamanho qualquer (usuário define) e que, além de mostrar os elementos do
vetor, deve ser mostrado também a quantidade de elementos pares desse
vetor. 
"""

tamanho_vetor = int(input('Informe qual o tamanho da lista: '))
vetores = []
vetores_pares = []
for i in range(tamanho_vetor):
    vetor = int(input(f'Informe um número [{i+1}/{tamanho_vetor}]: '))
    vetores.append(vetor)
    if vetor % 2 == 0:
        vetores_pares.append(vetor)
print(vetores)
print(len(vetores_pares))


#Maneira alternativa: 

# tamanho_vetor = int(input('Informe qual o tamanho da lista: '))
# vetores = []
# vetores_pares = 0
# for i in range(tamanho_vetor):
#     vetor = int(input(f'Informe um número [{i+1}/{tamanho_vetor}]: '))
#     vetores.append(vetor)
#     if vetor % 2 == 0:
#         vetores_pares += 1
# print(vetores)
# print(vetores_pares)
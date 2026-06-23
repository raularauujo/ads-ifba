"""
5. Elaborar um programa que lê um conjunto de vários valores inteiros e os
coloca em 2 vetores conforme forem pares ou ímpares (um vetor para números
pares e um vetor para números ímpares). O tamanho do vetor é de 5 posições.
Quando algum vetor estiver cheio, ele deverá ser exibido na tela. Cada vetor
pode ser preenchido tantas vezes quantas forem necessárias. Caso a leitura seja
finalizada sem o preenchimento completo de algum vetor, os vetores serão
exibidos. 
"""

vet_par = []
vet_imp = []

while True:
    numero = int(input('Informe um valor inteiro("0" para encerrar): '))
    if numero == 0:
        break
    if numero % 2 == 0:
        vet_par.append(numero)
    else:
        vet_imp.append(numero)
    if len(vet_par) == 5:
        print(f'Lista de números pares: {vet_par}')
        vet_par = []
    elif len(vet_imp) == 5:
        print(f'Lista de números ímpares: {vet_imp}')
        vet_imp = []
if len(vet_par) > 0:
    print(f'Sobras dos pares: {vet_par}')
    
if len(vet_imp) > 0:
    print(f'Sobras dos ímpares: {vet_imp}')
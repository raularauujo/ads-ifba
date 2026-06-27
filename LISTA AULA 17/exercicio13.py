"""
13. Faça um programa que leia uma lista de 15 posições de números reais e,
posteriormente, leia um código numérico inteiro e: se o código for zero, termine
o programa. Se o código for 1, mostre a lista na ordem direta. Se o código for 2,
mostre a lista na ordem inversa. Se o código for 3, atualize os numeros da lista. 
"""

vetor = []

for i in range(15):
    numero = float(input(f'Informe 15 números[{i+1}/15]: '))
    vetor.append(numero)

while True:
    entrada = int(input('ENTRADA: '))
    if entrada == 0:
        break
    elif entrada == 1:
        print(vetor)
    elif entrada == 2:
        print(vetor[::-1])
    elif entrada == 3:
        for i in range(15):
            vetor[i] = float(input(f'Informe o novo número para a posição [{i+1}/15]: '))
    else:
        print("Entrada Inválida.")
"""
18. Escreva um programa que calcule e imprima a média de vários inteiros.
Admita que o último valor lido com input é o sentinela 9999. Use a estrutura
while.
"""

soma = 0
contador = 0

print("=== CÁLCULO DE MÉDIA ===")
print("Digite os números inteiros (Digite 9999 para encerrar e ver a média)")

while True:
    numero = int(input('\nEntre com um número inteiro: '))
    
    if numero == 9999:
        break
    soma = soma + numero      
    contador = contador + 1  

if contador == 0:
    print('\nNenhum número válido foi digitado para calcular a média.')
else:
    media = soma / contador
    print(f'\nQuantidade de números lidos: {contador}')
    print(f'Soma total: {soma}')
    print(f'A média dos números digitados é: {media:.2f}')
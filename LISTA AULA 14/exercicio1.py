"""
1. Escreva um programa que calcule o quadrado e o cubo de 10 número inteiros
fornecido pelo usuário. Use uma estrutura de repetição (usando for) controlada
por contador para solucionar desse problema. 
"""

for i in range(10):
    numero = int(input('Número: '))
    quadrado = numero**2
    cubo = numero**3
    print(f'\nQuadrado do número: {quadrado}\n'
          f'Cubo do número: {cubo}'
          )
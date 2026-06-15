"""
2. Modifique o programa anterior de tal forma que o usuário decida quando
abortar o programa, isto é, seu programa deve perguntar ao usuário se deseja
abortar ou não o programa. Use a estrutura de repetição while controlada por
sentinela. 
"""

continuar = 's'

while continuar == 's':
    numero = int(input('Número: '))
    quadrado = numero**2
    cubo = numero**3
    print(f'\nQuadrado do número: {quadrado}\n'
          f'Cubo do número: {cubo}'
          )
    continuar = input("\nDeseja continuar o programa? (s/n): ").lower()
print(
    'Programa Encerrado!'
)
"""
3. Sabendo que a área de um triangula é calculada pela fórmula 𝐴 = 𝑏 ∗ ℎ/2,
onde 𝑏 e ℎ são respectivamente a base e a altura do triangulo. Crie um programa
que receba do usuário a base e altura do triangulo, calcule a área usando a
fórmula e mostre o resultado para o usuário. Construa uma estrutura de repetição
(usando while controlada por sentinela) para a solução desse problema. Ao final
de cada iteração/processamento, seu programa deve perguntar ao usuário se
deseja calcular a área de um novo triângulo ou se deseja encerrar o programa. 
"""

continuar = 's'

while continuar == 's':
    b = float(input("\nBase do triângulo: "))
    h = float(input("\nAltura do triângulo: "))
    a = b * h / 2
    print(f'\nÁrea do triângulo: {a}')
    continuar = input('\nDeseja calcular a área de outro triângulo? (s/n): ')
print(
      'Programa encerrado!'
      )
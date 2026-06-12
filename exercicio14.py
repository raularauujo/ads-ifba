"""
14. Escreva um programa que leia o lado de um quadrado e então imprima o
quadrado com asteriscos. Seu programa deve funcionar com quadrados de
todos os tamanhos entre 0 e 20. Por exemplo, se seu programa recebe o valor
4, deve imprimir (Use a estrutura for.): 
"""

while True:
    lado_quadrado = int(input('\nImprimiremos um quadrado com a quantidade de lados informada pelo usuário.\n'
                                'O programa funciona com todos os tamanhos de 0 a 20.\n'\
                                    'Informe quantos lados o quadrado possui: '))
    if lado_quadrado < 0 or lado_quadrado > 20:
        print('\nQuantidade inválida, informe novamente.\n')
    else:
        for i in range(lado_quadrado):
            print('* '*lado_quadrado)
"""
15. Modifique o programa do exercício anterior para imprimir um quadrado
vazado. Por exemplo, se seu programa recebe o valor 5, deve imprimir (Use a
estrutura for.): 
"""

while True:
    lado_quadrado = int(input('\nImprimiremos um quadrado com a quantidade de lados informada pelo usuário.\n'
                                'O programa funciona com todos os tamanhos de 0 a 20.\n'
                                    'Informe quantos lados o quadrado possui: '))
    if lado_quadrado <= 0 or lado_quadrado > 20:
        print('\nQuantidade inválida, informe novamente.\n')
    elif lado_quadrado == 1:
        print('*')
    else:
        print()
        print('*' * lado_quadrado)
        espacos = lado_quadrado - 2
        for i in range(espacos):
            print('*' + (' ' * espacos) + '*')
        print('*' * lado_quadrado)

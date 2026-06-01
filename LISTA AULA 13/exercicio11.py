"""
11. Dados os coeficientes (a≠0, b e c) de uma equação do 2º grau, calcule e
informe suas raízes reais, usando a fórmula de Báskara a seguir: 
"""

print('Calculadora de Báskara \nInforme os coeficientes')

a = int(input('Primeiro coeficiente: '))
b = int(input('Segundo coeficiente: '))
c = int(input('Terceiro coeficiente: '))

if a != 0:
    delta = b**2 - 4*a*c
    print("Delta é {}".format(delta))
    if delta >= 0:
        x1 = (-b + (delta)**0.5) / (2*a)
        x2 = (-b - (delta)**0.5) / (2*a)
        print('As raízes da equação são: x1 = {:.2f} e x2 = {:.2f}.'.format(x1, x2))
    else:
        print('O resultado de delta não pode ser negativo')
else:
    print('O valor no coeficiente "a" deve ser diferente de 0')
"""
8. Modifique o programa do exercício anterior para que informe os dois maiores
números do conjunto. Use a estrutura for. 
"""

maior = 0
maior2 = 0

for cont in range(1, 11):
    print(f'\n[{cont}/10]')
    num = int(input('Informe um número: '))
    if cont == 1:
        maior = num
    elif num > maior:
        maior2 = maior
        maior = num
print(f'Os maiores números digitados foram: {maior} e {maior2}')
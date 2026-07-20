"""
8. Escreva um programa que leia 10 números reais e informe:
a) a média dos elementos (existe uma a função sum que pode ser usada
para auxiliar);
b) o maior e menor elemento (use as funções max e min);
c) a lista ordenada em ordem crescente (MÉTODO sort);
d) a lista ordenada em ordem decrescente (MÉTODO sort com parametro
reverse);
"""

lista = []

for i in range(10):
    entrada = float(input(f'Número inteiro [{i+1}/10]: '))
    lista.append(entrada)
print(f'\na): {sum(lista) / len(lista)}\n'
      f'b): {max(lista)} | {min(lista)}\n')
lista.sort()
lista_crescente = list(lista)

lista.sort(reverse=True)
lista_decrescente = list(lista)

print(f'c): {lista_crescente}\n'
      f'd): {lista_decrescente}')
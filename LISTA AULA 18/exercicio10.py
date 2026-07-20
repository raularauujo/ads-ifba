"""
 10. Faça um programa que leia um código numérico inteiro e uma lista de 15
posições de números reais. Se o código for zero, termine o programa. Se o
código for 1, mostre a lista na ordem direta. Se o código for 2, mostre a lista na
ordem inversa (use o método reverse). 
"""

lista_numeros = []


print("Digite 15 números reais:")
for i in range(15):
    num = float(input(f"Número {i+1}: "))
    lista_numeros.append(num)

while True:
    print("\n--- MENU ---")
    print("0 - Terminar o programa")
    print("1 - Mostrar a lista na ordem direta")
    print("2 - Mostrar a lista na ordem inversa")
    
    codigo = int(input("Digite o código: "))
    
    if codigo == 0:
        print("Programa encerrado.")
        break
        
    elif codigo == 1:
        print(f"Lista na ordem direta: {lista_numeros}")
        
    elif codigo == 2:
        lista_inversa = lista_numeros.copy()
        lista_inversa.reverse()
        print(f"Lista na ordem inversa: {lista_inversa}")
        
    else:
        print("Código inválido! Tente novamente.")
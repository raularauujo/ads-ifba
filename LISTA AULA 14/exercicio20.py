"""
20. Um triângulo retângulo poder ter lados que sejam todos inteiros. O conjunto
de três valores inteiros para os lados de um triângulo retângulo é chamado
números de Pitágoras. Os três números devem satisfazer o teorema de
Pitágoras

hipotenusa² = cateto1² + cateto2²

encontre todos os números de Pitágoras para cateto1, cateto2 e hipotenusa
menores que 500. Use três laços for aninhados que simplesmente
experimentem todas as possibilidades. Este é um exemplo de algoritmo por
“força bruta”. Ela não é esteticamente agradável para muitas pessoas,
entretanto, há um número grande de problemas interessantes para os quais o
único algoritmo de solução conhecida é deste tipo. 
"""

print("Cateto 1 | Cateto 2 | Hipotenusa")

for cateto1 in range(1, 500):
    for cateto2 in range(cateto1 , 500):
        for hipotenusa in range(cateto2, 500):
            if (cateto1**2) + (cateto2**2) == (hipotenusa**2):
                print(
                    f'{cateto1:^8} | {cateto2:^8} | {hipotenusa:^10}')
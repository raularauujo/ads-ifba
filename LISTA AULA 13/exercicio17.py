"""
17. O número 3025 possui uma característica interessante, sendo a seguinte:
30 + 25 = 55 e
55² = 3025
Elabore um programa que verifique se um número inteiro de quatro
algarismos(digitado) tem essa propriedade ou não.
"""

x = int(input("Informe um valor de 4 algarismos: "))

if 1000 <= x <= 9999:
    primeiros_dois = x//100
    ultimos_dois = x%100

    y = primeiros_dois + ultimos_dois

    z = y**2

    print("{} + {} = {}, {}² = {}".format(primeiros_dois, ultimos_dois, y, y, z))

    if z == x:
        print("A condição se aplica")
    else:
        print("A condição não se aplica")
else:
    print("O valor não tem 4 algarismos")
"""
Toy Story e inventário de brinquedos
"""

print("Informe a quantidade de brinquedos citados a serem armazenados:")

woody =int(input("Brinquedos Woody: "))
buzz = int(input("Brinquedos Buzz: "))
rex =  int(input("Brinquedos Rex: "))

peso_total = (woody * 0.8) + (buzz * 1.2) + (rex * 2.5)

caixas = int(peso_total//5) + (1 if peso_total % 5 > 0 else 0)

print("O peso total dos brinquedos é de {}".format(peso_total))
print("A quantidade de caixas necessárias é de {}".format(caixas))
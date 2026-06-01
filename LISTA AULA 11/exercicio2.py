"""
Combustível ou Elétrico
"""

distancia_km = float(input("Digite a distância que você irá percorrer: "))
preco_gasolina = float(input("Qual o preço atual da gasolina? "))

custo_gasolina = (preco_gasolina*distancia_km)/12
custo_eletrico = (distancia_km*0.50)/7

print("O custo da viagem com gasolina será de R${:.2f} \nO custo com carro elétrico será de R${:.2f}.".format(custo_gasolina, custo_eletrico))
"""
25. Escreva um programa para calcular a quantidade de litros de combustível
gasta em uma viagem, utilizando-se um automóvel que faz 12 km por litro. Para
obter o cálculo, o usuário deverá fornecer os seguintes dados:
a) o tempo gasto na viagem em horas e;
b) a velocidade média durante a mesma.
Desta forma, será possível obter a distância percorrida com a fórmula
𝑑𝑖𝑠𝑡â𝑛𝑐𝑖𝑎 = 𝑡𝑒𝑚𝑝𝑜 ∗ 𝑣𝑒𝑙𝑜𝑐𝑖𝑑𝑎𝑑𝑒. Tendo o valor da distância, basta calcular a
quantidade de litros de combustível utilizada na viagem com a seguinte fórmula:
𝑙𝑖𝑡𝑟𝑜𝑠𝑈𝑠𝑎𝑑𝑜𝑠 = 𝑑𝑖𝑠𝑡â𝑛𝑐𝑖𝑎/12. O programa deverá apresentar os seguintes
valores:
a) a velocidade média;
b) o tempo gasto na viagem;
c) a distância percorrida e;
d) a quantidade de litros de combustível utilizada na viagem. 
"""

GASTO_AUTOMOVEL = 12
print("CALCULADORA GASTO DE COMBUSTÍVEL")

tempo_viagem = float(input("Informe o tempo de viagem (horas): "))
velocidade_media = float(input("Informe qual foi a velocidade média (KM/h): "))

distancia = tempo_viagem*velocidade_media
litros_usados = distancia/GASTO_AUTOMOVEL

print("\nSua velocidade média foi de {:.1f}km/h em {:.1f} horas. \nPercorreu {:.1f}kms e gastou aproximadamente {:.1f} litros de combustível na viagem.".format(velocidade_media, tempo_viagem, distancia, litros_usados))
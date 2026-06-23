"""
3. Simulador de Promoção – Várias Compras

Uma loja está realizando promoções em dias específicos da semana.

Crie um programa que:

Solicite o valor da compra.
Solicite o dia da semana.
Calcule o desconto de acordo com o dia informado.
Repita até que o valor digitado seja 0.

Regras:

Terça-feira → 20% de desconto
Quinta-feira → 15% de desconto
Outros dias → sem desconto

Ao final mostrar:

total de compras realizadas;
valor total vendido;
valor total concedido em descontos.
"""

DESCONTO_TERCA = 0.2
DESCONTO_TERCA_STRING = "20%"
DESCONTO_QUINTA = 0.15
DESCONTO_QUINTA_STRING = "15%"

print("SIMULADOR DE PROMOÇÕES")

valor_total = 0
total_compras = 0
total_desconto = 0

while True:
    valor_compra = float(input('\nInforme o valor da compra (0 PARA ENCERRAR): '))
    if valor_compra == 0:
        break
    else:
        dia_semana = int(input(
        f"\n1) TERÇA-FEIRA ({DESCONTO_TERCA_STRING} De Desconto)\n"
        f"2) QUINTA-FEIRA ({DESCONTO_QUINTA_STRING} De Desconto)\n"
        f"3) OUTRO DIA\n"
        "\nInforme que dia é hoje: "
        ))
        if dia_semana == 1:
            desconto = valor_compra*DESCONTO_TERCA
        elif dia_semana == 2:
            desconto = valor_compra*DESCONTO_QUINTA
        else:
            desconto = 0
            if dia_semana != 3:
                print("Entrada Inválida | Desconto não aplicado.")
        valor_total += valor_compra
        total_compras += 1
        total_desconto += desconto

valor_final = valor_total - total_desconto

print(
    f"\nTotal de compras realizadas: {total_compras}\n"
    f"Valor total sem descontos: R${valor_total}\n"
    f"Valor total dos descontos: R${total_desconto:.2f}\n"
    f"Valor final da compra: R${valor_final:.2f}\n"
    )
"""
3. Simulador de Promoção
Uma loja está realizando promoções em dias específicos da semana.
Crie um programa que:
1. Solicite o valor da compra.
2. Solicite o dia da semana.
3. Calcule o desconto de acordo com o dia informado.
4. Mostre:
 - valor original
 - percentual de desconto
 - valor final da compra
Regras:
- Terça-feira → 20% de desconto
- Quinta-feira → 15% de desconto
- Outros dias → sem desconto
"""

DESCONTO_TERCA = 0.2
DESCONTO_TERCA_STRING = "20%"
DESCONTO_QUINTA = 0.15
DESCONTO_QUINTA_STRING = "15%"

print("SIMULADOR DE PROMOÇÕES")
valor_compra = float(input("\nInforme o valor da compra: "))

if valor_compra > 0:
    dia_semana = int(input("\n1) TERÇA-FEIRA (20% De Desconto) \n2) QUINTA-FEIRA (15% De Desconto) \n3) OUTRO DIA \nInforme que dia é hoje: "))
    
    if dia_semana == 1:
        desconto = valor_compra*DESCONTO_TERCA
        dia_extenso = "Terça"
        desconto_extenso = DESCONTO_TERCA_STRING
    elif dia_semana == 2:
        desconto = valor_compra*DESCONTO_QUINTA
        dia_extenso = "Quinta"
        desconto_extenso = DESCONTO_QUINTA_STRING
    elif dia_semana == 3:
        desconto = 0
        dia_extenso = "Dia sem desconto"
        desconto_extenso = "0%"
    else:
        print("Entrada inválida")
        exit()

    valor_final = valor_compra - desconto
    print("\nVALOR DA COMPRA: R${:.2f} \nDIA DA SEMANA: {} \nDESCONTO APLICADO: {} \nVALOR FINAL: R${:.2f}".format(valor_compra, dia_extenso, desconto_extenso, valor_final))
    print("\nFIM")
else:
    print("Valor de compra inválido.")
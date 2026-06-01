"""
4. Conta de Energia
Crie um programa que calcule o valor da conta de energia elétrica.
O programa deve:
1. Solicitar o consumo de energia em kWh.
2. Calcular o valor da conta de acordo com a faixa de consumo.
3. Mostrar:
 - consumo informado
 - valor por kWh
 - valor total da conta
Regras:
- Até 100 kWh → R$0,50 por kWh
- De 101 até 200 kWh → R$0,75 por kWh
- Acima de 200 kWh → R$1,00 por kWh
"""
KWH_ATE_100 = 0.50
KWH_ATE_200 = 0.75
KWH_ACIMA_200 = 1.00

print("CALCULADORA CONTA DE ENERGIA")

consumo_energia = float(input("\nInforme o consumo de energia (kWh): "))

if consumo_energia > 0:
    if consumo_energia <= 100:
        valor_kwh = KWH_ATE_100
    elif consumo_energia <= 200:
        valor_kwh = KWH_ATE_200
    else:
        valor_kwh = KWH_ACIMA_200
    conta_energia = valor_kwh*consumo_energia
    print(f"Valor do kWh: R${valor_kwh:.2f}"
          f"\nValor total: R${conta_energia:.2f}")
else:
    print("Valor inválido.")
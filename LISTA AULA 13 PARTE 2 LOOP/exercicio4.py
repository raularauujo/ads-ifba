"""
4. Conta de Energia – Várias Residências

Crie um programa que calcule o valor da conta de energia elétrica de várias residências.

O programa deve:

Solicitar o consumo em kWh.
Calcular o valor da conta.
Repetir até que seja digitado 0.

Regras:

Até 100 kWh → R$0,50 por kWh
De 101 até 200 kWh → R$0,75 por kWh
Acima de 200 kWh → R$1,00 por kWh

Ao final mostrar:

quantidade de contas calculadas;
soma de todos os valores;
quantas contas ficaram em cada faixa de consumo.
"""

print("CONTA DE ENERGIA")

ATE_100 = 0.50
ATE_200 = 0.75
ACIMA_200 = 1

quantidade_contas = 0
consumo = 0
total_consumo = 0
ate_100 = 0
ate_200 = 0
acima_200 = 0

while True:
    consumo_energia = float(input(
    "Informe o consumo de energia (kWh): "
    ))
    if consumo_energia == 0:
        break
    else:
        quantidade_contas += 1
        if consumo_energia <= 100:
            ate_100 += 1
            consumo_valor = consumo_energia*ATE_100
        elif consumo_energia <= 200:
            ate_200 += 1
            consumo_valor = consumo_energia*ATE_200
        else:
            consumo_valor = consumo_energia*ACIMA_200
            acima_200 += 1
        total_consumo += consumo_valor
        print("\nInforme a próxima conta | '0' Para cancelar.") 
print(f"\nA quantidade de contas inseridas foi de {quantidade_contas}\n"
      f"A soma total dos valores foi de R${total_consumo}\n"
      f"Contas até 100kWh: {ate_100}\n"
      f"Contas até 200kWh: {ate_200}\n"
      f"Contas acima de 200kWh: {acima_200}"
)
print("\nProcesso encerrado.")
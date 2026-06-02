"""
7. Calculadora de Imposto – Vários Salários

Crie um programa que calcule o imposto sobre salários.

O programa deve:

Solicitar salários sucessivamente.
Calcular imposto.
Encerrar quando o salário informado for 0.

Regras:

Até R$2000 → isento
De R$2000,01 até R$5000 → 10%
Acima de R$5000 → 20%

Ao final mostrar:

quantidade de salários informados;
total arrecadado em impostos;
quantas pessoas ficaram isentas.
"""

ATE_5000 = 0.1
ACIMA_5000 = 0.20
pessoa_isenta = 0
contador_salario = 0
total_imposto = 0

while True:
    salario = float(input("\nInforme o seu salário(0 para encerrar): "))
    if salario > 0:
        contador_salario += 1
        print("\nSalário recebido!")
        if salario <= 2000:
            pessoa_isenta += 1
            imposto = 0
        elif salario <= 5000:
            imposto = salario*ATE_5000
        else:
            imposto = salario*ACIMA_5000
        total_imposto += imposto
    else:
        print(f"\n{contador_salario} salários foram informados.\n"
              f"Total arrecadado em imposto: R${total_imposto:.2f}\n"
              f"{pessoa_isenta} pessoas ficaram isentas."
              )
        break
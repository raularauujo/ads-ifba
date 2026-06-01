"""
7. Calculadora de Imposto
Crie um programa que calcule o imposto sobre o salário de uma pessoa.
O programa deve:
1. Solicitar o salário.
2. Verificar a faixa salarial.
3. Calcular o valor do imposto.
4. Mostrar:
 - salário informado
 - percentual do imposto
 - valor do imposto
 - salário após desconto
Regras:
- Até R$2000 → isento
- De R$2000,01 até R$5000 → 10%
- Acima de R$5000 → 20% 
"""

print("CALCULADORA DE IMPOSTO")
 
IMPOSTO_ATE_2000 = 0
IMPOSTO_0_STRING = "0%"
IMPOSTO_ATE_5000 = 0.1
IMPOSTO_10_STRING = "10%"
IMPOSTO_ACIMA_5000 = 0.2
IMPOSTO_20_STRING = "20%"
 
salario_inicial = float(input("\nSALÁRIO: "))
if salario_inicial > 1:
 
    if salario_inicial <= 2000:
        imposto = IMPOSTO_ATE_2000
        imposto_string = IMPOSTO_0_STRING
    elif salario_inicial <= 5000:
        imposto = IMPOSTO_ATE_5000
        imposto_string = IMPOSTO_10_STRING
    else:
        imposto = IMPOSTO_ACIMA_5000
        imposto_string = IMPOSTO_20_STRING
 
    valor_imposto = salario_inicial*imposto
    salario_final = salario_inicial - valor_imposto
 
    print(f"\nSALÁRIO INFORMADO: {salario_inicial:.2f}\n"
          f"PERCENTUAL IMPOSTO: {imposto_string}\n"
          f"VALOR IMPOSTO: {valor_imposto:.2f}\n"
          f"SALÁRIO FINAL: {salario_final:.2f}")
else:
    print("Salário é informado inválido.")
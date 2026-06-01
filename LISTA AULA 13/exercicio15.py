"""
15. Numa empresa paga-se R$ 19,50 a hora e recolhe-se para o imposto de
renda 10% dos salários acima de R$ 1500,00. Dado o número de horas
trabalhadas por um funcionário, informar o valor do seu salário líquido. 
"""

horas_trabalhadas = float(input("Informe quantas horas foram trabalhadas neste mês: "))

salario_bruto = horas_trabalhadas*19.50

print("\nSeu salário bruto é de R${}".format(salario_bruto))

if salario_bruto > 1500:
    print("\nCalculando imposto de renda...")
    ir = (10/100)*salario_bruto
    salario_liquido = salario_bruto - ir
    print('\nSeu salário líquido é de R${}'.format(salario_liquido))
else:
    print('\nSeu salário está abaixo de R$1500, não será aplicado imposto de renda.')

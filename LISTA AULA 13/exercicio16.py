"""
16. Uma empresa determinou um reajuste salarial de 5% a todos os seus
funcionários. Além disto, concedeu um abono de R$ 100,00 para aqueles que
recebem até R$ 750,00. Dado o valor do salário de um funcionário, informar para
quanto ele será reajustado
"""

salario_inicial = float(input("Informe seu salário bruto: "))

if salario_inicial <= 0:
    print("O valor informado é inválido")
else:
    reajuste = salario_inicial*0.05
    if salario_inicial <= 750:
        salario_inicial = salario_inicial + reajuste
        salario_final = salario_inicial + 100
        print("Seu salário teve um reajuste de R${:.2f}, com o abono de R$100 seu salário final é de R${:.2f}".format(reajuste, salario_final))
    else:
        salario_final = salario_inicial + reajuste
        print("Seu salário com o reajuste de 5%, ficou R${:.2f}".format(salario_final))
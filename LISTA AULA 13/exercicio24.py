"""
Escreva um programa que leia os seguintes dados de um funcionário de
uma empresa:
a) número de horas trabalhadas durante um mês;
b) o valor que recebe por hora;
c) o número de horas extras trabalhadas e;
d) o número de dependentes.
O seu programa deve calcular e imprimir o salário do funcionário. Observação:
sabe-se que para cada hora extra o valor recebido é o dobro do valor normal da
hora e que cada dependente acrescenta 5% ao salário normal (sem contabilizar
horas extras).
"""

print("INSIRA AS INFORMAÇÕES DO COLABORADOR\n")

horas_trabalhadas = float(input("Horas trabalhadas este mês: "))
valor_hora = float(input("Valor por hora(R$): "))
horas_extras = float(input("Horas extras trabalhadas:"))
dependentes = int(input("Número de dependentes: "))

salario_inicial = horas_trabalhadas*valor_hora
adicional_hextra = (horas_extras*valor_hora)*2
adicional_dependente = (salario_inicial*0.05) * dependentes
salario_final = salario_inicial + adicional_hextra + adicional_dependente

print("Seu salário inicial é R${:.2f}, você tem um adicional por horas extras de R${:.2f} e um abono por dependente de R${:.2f}".format(salario_inicial, adicional_hextra, adicional_dependente))
print("Seu salário final é R${:.2f}".format(salario_final))
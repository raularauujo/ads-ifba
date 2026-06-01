"""
14. Uma pessoa é obesa se seu índice de massa corpórea é superior a 30, tal
índice é a razão entre seu peso e o quadrado da sua altura. Escreva um
programa que receba o peso e a altura de uma pessoa e determine se ela está
ou não obesa.
"""

peso = float(input("Vamos calcular seu IMC, informe seu peso: "))
altura = float(input("Agora informe a sua altura: "))

imc = peso/altura**2
print("Seu IMC é de {:.1f}".format(imc))
if imc > 30:
    print("Obesidade")
else:
    print("Não obesidade")
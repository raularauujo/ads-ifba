"""
22. Crie um programa que receba três números inteiros (dia, mês e ano) e
mostre a idade da pessoa e a seguinte frase: "Voce faz aniversario em x de y",
tal que x é o dia de aniversário (numeral) e y é o nome do mês de aniversário
(mês por extenso). 
"""
ANO_ATUAL = 2026
print("Informe a sua data de aniversário (dia/mês/ano): \n")

dia = int(input("Dia: "))
if 1 <= dia <= 31:
    mes = int(input("Mes: "))
    if 1 <= mes <= 12:
        if mes == 1:
            mes = "Janeiro"
        elif mes == 2:
            mes = "Fevereiro"
        elif mes == 3:
            mes = "Março"
        elif mes == 4:
            mes = "Abril"
        elif mes == 5:
            mes = "Maio"
        elif mes == 6:
            mes = "Junho"
        elif mes == 7:
            mes = "Julho"
        elif mes == 8:
            mes = "Agosto"
        elif mes == 9:
            mes = "Setembro"
        elif mes == 10:
            mes = "Outubro"
        elif mes == 11:
            mes = "Novembro"
        elif mes == 12:
            mes = "Dezembro"           
        ano = int(input("Ano: "))
        if 1969 <= ano < 2027:
            idade = ANO_ATUAL - ano
            print("Você tem {} anos de idade. \nVocê faz aniversário em {} de {}".format(idade, dia, mes, dia, mes))
        else:
            print("Ano Inválido")
    else:
        print("Mês Inválido")
else:
    print("Dia Inválido")
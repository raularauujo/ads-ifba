"""
23. Crie um programa que exibe se um dia é dia útil, fim de semana ou dia
inválido dado o número referente ao dia (1 a 7). Considere que domingo é o dia
1 e sábado é o dia 7. Para dia útil e fins de semana, mostre também o nome do
dia. Exemplo: se o usuário digitar 3, mostre: "he um dia util - terca - feira". 
"""
DOMINGO = "Domingo"
SEGUNDA = "Segunda"
TERCA = "Terça"
QUARTA = "Quarta"
QUINTA = "Quinta"
SEXTA = "Sexta"
SABADO = "Sábado"

print("Informe qual dia é hoje \n1) Domingo \n2) Segunda\n3) Terça\n4) Quarta\n5) Quinta\n6) Sexta\n7) Sábado ")
entrada = int(input("Entrada: "))

if 1 <= entrada <= 7:
    if entrada == 1:
        dia = DOMINGO
    elif entrada == 2:
        dia = SEGUNDA
    elif entrada == 3:
        dia = TERCA
    elif entrada == 4:
        dia = QUARTA
    elif entrada == 5:
        dia = QUINTA
    elif entrada == 6:
        dia = SEXTA
    else:
        dia = SABADO
    if entrada ==  1 or entrada == 7:
        print("Hoje é {}, dia de descanso.".format(dia))
    else:
        print("Hoje é {}, dia útil.".format(dia))
else:
    print("Dia informado é inválido.")
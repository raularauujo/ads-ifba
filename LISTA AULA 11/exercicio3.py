"""
Interestelar - Viagem no Tempo
"""

idade_cooper = int(input("Qual a idade de Cooper atualmente? "))
nome_planeta = str(input("Qual o nome do planeta pra onde ele irá? "))
anos_planeta = int(input("Quantos anos ele passou no planeta {}? ".format(nome_planeta)))

idade_filha = 10*anos_planeta
idade_cooper_final = idade_cooper + anos_planeta

if idade_filha > 100:
    print("Cooper passou {} anos no planeta, hoje em dia ele tem {} anos de idade e sua filha morreu de velhice.".format(anos_planeta, idade_cooper_final))
else:
    print("Cooper passou {} anos no planeta, hoje sua filha tem {} anos e ele tem {} anos de idade".format(anos_planeta, idade_filha, idade_cooper_final))
"""
21. Um vendedor necessita de um programa que calcule o preço total devido
por um cliente. O programa deve receber o código de um produto e a quantidade
comprada e calcular o preço total usando a seguinte tabela:
Obs.: Mostrar a mensagem “Código inválido” caso o valor digitado não esteja de
acordo com a tabela. 
"""
PRODUTO_A = 1001 #Código dos produtos que estão na tabela da questão
PRODUTO_B = 1324
PRODUTO_C = 6548
PRODUTO_D = 987
PRODUTO_E = 7623
print("-=CÁLCULO VALOR A RECEBER=-")
print(PRODUTO_A, PRODUTO_B, PRODUTO_C, PRODUTO_D, PRODUTO_E)
produto = int(input("Código do produto a ser comprado: "))

if produto in [PRODUTO_A, PRODUTO_B, PRODUTO_C, PRODUTO_D, PRODUTO_E]:
    quantidade = int(input("Unidades do produto: "))
    if produto == 1001:
        preco_final = quantidade*5.32
    elif produto == 1324:
        preco_final = quantidade*6.45
    elif produto == 6548:
        preco_final = quantidade*2.37
    elif produto == 987:
        preco_final = quantidade*5.32
    elif produto == 7623:
        preco_final = quantidade*6.45 #Os números a serem multiplicados são os preços dos produtos que constam na tabela
    print("\nO preço ficou em R${:.2f}".format(preco_final))
else:
    print("Esse produto não existe.")
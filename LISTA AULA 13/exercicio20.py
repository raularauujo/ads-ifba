#exercícios 18 e 19 pulados por não se encaixarem no assunto atual.
"""
20. Crie um programa para identificar o valor a ser pago por um plano de saúde
dada a identificação da idade do conveniado, de acordo com um menu de
opções. Considere que todos pagam R$100 como taxa fixa mais um adicional
conforme a seguinte tabela:
1) crianças com menos de 10 anos pagam R$80;
2) conveniados com idade entre 10 e 30 anos pagam R$50;
3) conveniados com idade entre 40 e 60 anos pagam R$95 e;
4) conveniados com mais de 60 anos pagam R$130.
Inicialmente seu programa deve mostrar um menu de opções e aguardar o
usuário digitar uma das opções (inteiro de 1 a 4) correspondente à faixa de
idade do conveniado, conforme figura abaixo e, em seguida, calcular e
mostrar o valor do plano, considerando a faixa de idade do conveniado. 
"""
TAXA_FIXA = 100
print("-=CÁLCULO DO VALOR DO CONVÊNIO=-")
print("1) conveniado com idade menor que 10 anos \n2) Conveniado com idade entre 10 e 30 anos \n3) Conveniado com idade entre 31 e 60 anos \n4) Conveniado com idade acima de 60 anos")
entrada = int(input("Digite uma das opções (1 a 4) de acordo com a faixa de idade: "))
entrada_valida = 1 <= entrada <= 4
if entrada_valida:
    if entrada == 1:
        valor = 80
    elif entrada == 2:
        valor = 50
    elif entrada == 3:
        valor = 95
    else:
        valor = 130
    valor_final = TAXA_FIXA + valor
    print("Entrada {} selecionada, o valor ficou em R${}.".format(entrada, valor_final))
else:
    print("Entrada inválida")
"""
Divisão entre sócios
"""
investimento_socio_1 = float(input("Qual foi o investimento do primeiro sócio?"))
investimento_socio_2 = float(input("Qual foi o investimento do segundo sócio?"))
investimento_socio_3 = float(input("Qual foi o investimento do terceiro sócio?"))
soma_investimento = investimento_socio_1 + investimento_socio_2 + investimento_socio_3
lucro = int(input("Qual foi o lucro da empresa?"))

lucro_socio1 = ((investimento_socio_1/soma_investimento)*lucro)
lucro_socio2 = ((investimento_socio_2/soma_investimento)*lucro)
lucro_socio3 = ((investimento_socio_3/soma_investimento)*lucro)
print("O lucro dos sócios depois da porcentagem ficou respectivamente: {:.1f} \n {:.1f} \n {:.1f}".format(lucro_socio1, lucro_socio2, lucro_socio3))

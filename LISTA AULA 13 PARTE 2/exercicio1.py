"""
1. Caixa Eletrônico
Crie um programa que simule um caixa eletrônico.
O programa deve:
1. Solicitar ao usuário o valor que deseja sacar.
2. Verificar se o valor informado é válido.
Regras:
- O valor mínimo permitido para saque é R$10.
- O valor máximo permitido para saque é R$1000.
O programa deve mostrar:
- “Saque realizado com sucesso” caso o valor esteja dentro do limite permitido.
- “Valor inválido para saque” caso o valor seja menor que R$10 ou maior que R$1000. 
"""

print("CAIXA ELETRÔNICO")
print("REGRAS: \n1) Valor mínimo para saque é R$10 \n2) Valor máximo para saque é R$1000")
valor_saque = float(input("SAQUE: "))

if 10 <= valor_saque <= 1000:
    print("Saque realizado com sucesso.")
else:
    print("Valor inválido para saque.")
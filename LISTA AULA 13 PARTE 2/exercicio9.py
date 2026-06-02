"""
9. Simulação de Financiamento
Crie um programa que simule a aprovação de financiamento de um carro.
O programa deve:
1. Solicitar:
 - valor do carro
 - salário do comprador
2. Calcular o valor da parcela.
3. Verificar se o financiamento pode ser aprovado.
Considere:
- O financiamento será dividido em 48 parcelas.
- A parcela não pode ultrapassar 30% do salário do comprador.
O programa deve mostrar:
- valor da parcela
- percentual do salário comprometido
- situação do financiamento:
 - “Financiamento aprovado”
 - “Financiamento negado"
"""

print("SIMULAÇÃO FINANCIAMENTO\n")

PARCELA = 48
LIMITE = 0.3

valor_carro = float(input("VALOR DO VEÍCULO: "))

salario_comprador = float(input("SALARIO COMPRADOR: "))

if valor_carro > 0 and salario_comprador > 0:
    parcela = valor_carro/PARCELA
    salario_limite = parcela/salario_comprador
    if salario_limite <= LIMITE:
        print(f'\nValor da parcela: {parcela:.2f}\n'
          f'Percentual do salário reservado: {salario_limite*100:.2f}%'
          f'\nFinanciamento Aprovado.')
    else:
        print("\nFinanciamento Negado.")
else:
    print("\nNÃO SERÁ POSSÍVEL REALIZAR O FINANCIAMENTO.") 


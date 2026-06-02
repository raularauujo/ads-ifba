"""
9. Simulação de Financiamento – Atendimento da Loja

Crie um programa que simule aprovação de financiamento.

O programa deve:

Solicitar:
valor do carro
salário do comprador
Calcular o valor da parcela.
Verificar aprovação.

Considere:

financiamento em 48 parcelas
parcela não pode ultrapassar 30% do salário
    
O programa deve repetir até que o valor do carro digitado seja 0.

Ao final mostrar:

quantidade de clientes atendidos;
quantidade de financiamentos aprovados;
quantidade de financiamentos negados.
"""

FINANCIAMENTO = 48
LIMITE = 0.3

cliente = 0
financiamento_aprovado = 0
financiamento_reprovado = 0

while True:
    valor_carro = float(input("Informe o valor do carro(0 Para Encerrar): "))
    if valor_carro == 0:
        break
    else:
        salario = float(input("\nInforme seu salário mensal: "))
        parcela = valor_carro/FINANCIAMENTO
        salario_limite = salario*LIMITE
        cliente += 1
        if parcela <= salario_limite:
            print('\nFinanciamento Aprovado!\n')
            financiamento_aprovado += 1
        else:
            print('\nFinanciamento Negado.')
            financiamento_reprovado += 1
print(
    f'\nQuantidade de clientes: {cliente}\n'
    f'Financiamentos aprovados: {financiamento_aprovado}\n'
    f'Financiamentos reprovados: {financiamento_reprovado}'
    )
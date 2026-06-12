"""
10. Desenvolva um programa que determine se um cliente de uma loja de
departamentos excedeu o limite de crédito de sua conta. Os seguintes dados de
cada cliente estão disponíveis:
(a) Número da Conta
(b) Saldo devedor no início do mês
(c) Total de itens cobrados ao cliente no mês em questão
(d) Total de créditos aplicados a conta do cliente no mês
(e) Limite de crédito permitido
O programa deve receber esses dados e calcular o novo saldo (novo saldo =
saldo devedor + cobranças - créditos) e determinar se o novo saldo supera o
limite de crédito do cliente. Para os clientes cujo limite de credito foi excedido, o
programa deve exibir o número da conta do cliente, o limite de crédito e a
mensagem: Limite de Crédito Excedido. Use a estrutura while. 
"""

while True:
    numero_conta = int(input('Informe o número da conta (0 para finalizar): '))
    if numero_conta == 0:
        print('\nPrograma Encerrado.')
        break
    elif numero_conta < 0:
        print('Número da conta inválido.')
        continue 
    saldo_inicio = float(input('\nEntre com o saldo inicial: '))
    total_cobranca = float(input('\nEntre com o total de cobranças: '))
    total_credito = float(input('\nEntre com o total de créditos: '))
    limite_credito = float(input('\nEntre com o limite de crédito: '))
        
    novo_saldo = saldo_inicio + total_cobranca - total_credito

    print(
        f'\nConta: {numero_conta}\n'
        f'Limite de crédito {limite_credito:.2f}\n'
        f'Saldo: {novo_saldo:.2f}'
        )
    if novo_saldo > limite_credito:
        print('Limite de Crédito Excedido.\n')
    else:
        print('Crédito dentro do limite.')
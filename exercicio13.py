"""
13. Desenvolva um programa que determine o pagamento bruto de cada um
de vários empregados. A companhia paga um valor de uma “hora normal” pelas
primeiras 40 horas trabalhadas e paga uma “hora extra” (uma vez e meia a hora
normal) para cada hora trabalhada depois de completadas as primeiras 40 horas.
Você recebeu uma lista de empregados da companhia, o número de horas que
cada empregado trabalhou durante a semana e o valor da “hora normal” de cada
empregado. Seu programa deve determinar e exibir o pagamento bruto de cada
empregado.
"""

while True:
    horas_trabalhadas = int(input('\nEntre com o número de horas trabalhadas' 
                                '(VALOR NEGATIVO para finalizar.): '
                                ))
    if horas_trabalhadas < 0:
        break
    valor_hora_normal = float(input('\nEntre com o valor da hora normal: '))
    if horas_trabalhadas <= 40:
        pagamento_salario = horas_trabalhadas * valor_hora_normal
    else:
        hora_extra = horas_trabalhadas - 40
        valor_hora_extra = valor_hora_normal * 1.5
        pagamento_hora_extra = hora_extra * valor_hora_extra


        pagamento_salario = 40 * valor_hora_normal + pagamento_hora_extra
    print(f'\nSalário: R${pagamento_salario:.2f}')
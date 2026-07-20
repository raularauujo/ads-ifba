"""
Escreva um programa que [Entrada]: receba do usuário: 1) o valor base de indenização por um plano de saúde; 
2) a idade do paciente indenizado e; 
3) o nome completo do paciente. 
[Processamento]: Seu programa deve calcular o reajuste de indenização sobre o valor base de acordo com a idade do paciente.
Seu programa deve aumentar o valor da indenização em: 
30% se o paciente tiver até 12 anos; 
10% se o paciente tiver idade entre 13 e 49 anos (inclusive); 
15% se o paciente tiver idade entre 50 e 65 anos (inclusive) e; 
35% se o paciente tiver idade acima de 65 anos. 
[Saída]: AO FINAL, SOMENTE AO FINAL, Seu programe deve mostrar (um paciente por linha): 
o nome do paciente, a idade do paciente e qual foi o valor da indenização reajustado. Obs: 
o usuário deve fazer esse procedimento para quantos clientes ELE QUISER. Dica: 
use uma matriz de N linhas por 4 colunas. Quando você não sabe a dimensão da matriz 
(quantidade de linhas, nesse caso), você pode usar o append nas linhas.
"""

matriz_pacientes = []

ATE_12 = 0.3
ATE_49 = 0.1
ATE_65 = 0.15
ACIMA_65 = 0.35
pct_reajuste = 0
matriz = []
continuar = 'S'
while True:
    if continuar != 'S':
        break
    paciente = []
    nome_paciente = input('NOME PACIENTE: ')
    base_indenizacao = float(input('VALOR DO PLANO DE SAÚDE: '))
    idade_paciente = int(input('IDADE DO PACIENTE: '))

    if idade_paciente <= 12:
        pct_reajuste = ATE_12
    elif idade_paciente <= 49:
        pct_reajuste = ATE_49
    elif idade_paciente <= 65:
        pct_reajuste = ATE_65
    else:
        pct_reajuste = ACIMA_65
    valor_reajustado = base_indenizacao * pct_reajuste
    valor_final = base_indenizacao + valor_reajustado
    paciente.append(nome_paciente)
    paciente.append(idade_paciente)
    paciente.append(base_indenizacao)
    paciente.append(valor_final)
    matriz.append(paciente)

    continuar = input('\nDeseja cadastrar outro paciente? (s/n): ').upper()
print("\nRELATÓRIO DE PACIENTES INDENIZADOS")
for paciente in matriz:
    nome = paciente[0]
    idade = paciente[1]
    valor_com_reajuste = paciente[3]
    
    print(f"Paciente: {nome} | Idade: {idade} anos | Indenização Reajustada: R$ {valor_com_reajuste:.2f}")
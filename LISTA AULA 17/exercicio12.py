"""
12. Escreva um programa que [Entrada]: receba do usuário: 1) o valor base
de indenização por um plano de saúde; 2) a idade do paciente indenizado e; 3)
o nome completo do paciente. [Processamento]: Seu programa deve calcular o
reajuste de indenização sobre o valor base de acordo com a idade do paciente.
Seu programa deve aumentar o valor da indenização em: 30% se o paciente tiver
até 12 anos; 10% se o paciente tiver idade entre 13 e 49 anos (inclusive); 15%
se o paciente tiver idade entre 50 e 65 anos (inclusive) e; 35% se o paciente tiver
idade acima de 65 anos. [Saída]: AO FINAL, SOMENTE AO FINAL, seu
programe deve mostrar (um paciente por linha): o nome do paciente, a idade do
paciente e qual foi o valor da indenização reajustado. Obs: o usuário deve fazer
esse procedimento para quantos clientes ELE QUISER. Dica: voce PODE usar três vetores: 
um para os nomes, outro para as idades e outro para as indenizações reajustadas. 
"""

#Até 12 anos | Entre 13 e 49 anos | Entre 50 e 65 anos | Acima de 65
ATE_12 = 0.3
ATE_49 = 0.1
ATE_65 = 0.15
ACIMA_65 = 0.35
indenizacao = []
idades = []
nomes = []
valor_indenizacao = []
contagem_pessoas = 0

while True:
    vlr_indenizacao = float(input('(0 PARA ENCERRAR) Valor base de indenização do plano de saúde: '))
    if vlr_indenizacao == 0:
        break
    else:
        idade_paciente = int(input('Idade do paciente: '))
        if 0 < idade_paciente <= 12:
            reajuste = ATE_12
        elif 12 < idade_paciente <= 49:
            reajuste = ATE_49
        elif 49 < idade_paciente <= 65:
            reajuste = ATE_65
        elif idade_paciente > 65:
            reajuste = ACIMA_65
        else:
            print('Valor inválido.')
        if idade_paciente > 0:
            nome_paciente = input('Nome do paciente: ')
            indenizacao.append(vlr_indenizacao)
            idades.append(idade_paciente)
            nomes.append(nome_paciente)
            vlr_reajuste = vlr_indenizacao * reajuste
            vlr_indenizacao_final = vlr_indenizacao + vlr_reajuste
            valor_indenizacao.append(vlr_indenizacao_final)
            contagem_pessoas += 1
for i in range(contagem_pessoas):
    print(f'\nNome do paciente: {nomes[i]}\n'
        f'Idade do paciente: {idades[i]}\n'
        f'Valor final da indenização: R${valor_indenizacao[i]}\n'
        )

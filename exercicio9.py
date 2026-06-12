"""
9. Tendo em vista o alto preço da gasolina, os motoristas estão preocupados
com a quilometragem percorrida por seus automóveis. Um motorista fez o
controle enchendo várias vezes o tanque e registrando os quilômetros
percorridos e os litros necessários para encher o tanque. Desenvolva um
programa que receba como dados a quilometragem dirigida e os litros usados
para encher o tanque. O programa deve calcular e exibir a quilometragem por
litro para cada recompletamento. Depois de processar todas as informações o
programa deve calcular e exibir a média de quilômetros por litro obtida para todos
os recompletamentos. Use a estrutura while.
"""
litros_total = 0
km_total = 0
while True:
    litros_usados = float(input('\nLitros gastos(0 para encerrar): '))
    if litros_usados == 0:
        break
    else:
        km_percorrido = float(input('\nQuilometragem: '))
        km_por_litro = km_percorrido/litros_usados
        litros_total += litros_usados
        km_total += km_percorrido

        print(f'\nA taxa km/litro para esse tanque foi: {km_por_litro:.2f}')
taxa_total = km_total/litros_total
print(f'A taxa total de km/litro foi: {taxa_total:.2f}')
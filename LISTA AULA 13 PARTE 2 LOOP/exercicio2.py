"""
2. Cadastro para Evento – Controle de Entrada

Crie um programa para controlar a entrada em um evento.

O programa deve:

Solicitar o nome e a idade de várias pessoas.
Verificar se cada pessoa pode entrar no evento.

Regras:

Apenas pessoas com 18 anos ou mais podem entrar.
O programa deve continuar até que seja digitado “fim” no nome.
Ao final mostrar:
total de pessoas cadastradas;
quantidade de entradas permitidas;
quantidade de entradas não permitidas.
"""

print("CADASTRO EVENTO")

REGRA_IDADE = 18
contador_total = 0
entrada_permitida = 0
entrada_negada = 0

while True:
    nome = input("\nInforme o nome do convidado: ")
    if nome.lower() != "fim":
        idade = int(input("\nInforme a idade do convidado: "))
        contador_total += 1
        if idade >= REGRA_IDADE:
            entrada_permitida += 1
            print("Entrada permitida!")
        else:
            entrada_negada += 1
            print("Entrada negada.")
    else:
        break
print(
        f"\nTOTAL CADASTROS: {contador_total}\n" 
        f"ENTRADAS PERMITIDAS: {entrada_permitida}\n" 
        f"ENTRADAS NEGADAS: {entrada_negada}"
        )
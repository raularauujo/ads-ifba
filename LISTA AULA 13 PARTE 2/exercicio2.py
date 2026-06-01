"""
2. Cadastro para Evento
Crie um programa para controlar a entrada em um evento.
O programa deve:
1. Solicitar o nome da pessoa.
2. Solicitar a idade da pessoa.
3. Verificar se ela pode entrar no evento.
Regras:
- Apenas pessoas com 18 anos ou mais podem entrar.
O programa deve mostrar:
- Nome da pessoa.
- Situação da entrada:
 - “Entrada permitida”
 - “Entrada não permitida” 
"""

print("CADASTRO PARA EVENTO")

nome = input("Informe o seu nome: ")
idade = int(input("Informe sua idade: "))

if idade >= 18:
    print("{}, entrada permitida".format(nome))
else:
    print("{}, entrada não permitida".format(nome))
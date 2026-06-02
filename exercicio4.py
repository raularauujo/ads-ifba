"""
4. Escreva um programa que leia três notas de um aluno e a quantidade de faltas
e determine se o aluno está aprovado, em recuperação ou reprovado. Considere
que o a) aluno será reprovado se exceder o limite de 17 faltas OU se sua média
for menor que 3.0; b) será aprovado se a quantidade de faltas for menor ou igual
a 17 E obter média maior ou igual a 7.0 e, c) estará na recuperação se a
quantidade de faltas for menor ou igual a 17 E obtiver média entre 3.0 e 6.9
(inclusive). Construa uma estrutura de repetição (usando for) para a solução
desse problema. Considere que o programa deve ser executado para 5 alunos. 
"""

for i in range(5):
    nota_1 = float(input('AV1: '))
    nota_2 = float(input('AV2: '))
    nota_3 = float(input('AV3: '))
    faltas = int(input('Faltas: '))
    media = (nota_1 + nota_2 + nota_3) / 3

    print(f'\nA média do aluno é de {media:.1f}\n'
          f'O aluno tem {faltas} faltas')
    if faltas > 17 or media < 3:
        print('\nAluno reprovado.\n')
    elif media < 7:
        print('\nAluno está de recuperação.\n')
    else:
        print('\nAluno aprovado!\n')
print('Programa encerrado.')
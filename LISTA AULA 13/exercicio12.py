"""
12. Escreva um programa que leia três notas de um aluno e a quantidade de
faltas e determine se o aluno está aprovado, em recuperação ou reprovado.
Considere que o aluno será reprovado se exceder o limite de 17 faltas OU se
sua média for menor que 3.5, será aprovado se NÃO exceder o limite de faltas
E obter média maior ou igual a 7.0 e estará na recuperação se não exceder o
limite de faltas E obtiver média entre 3.5 e 7.0.
"""

aluno = input("Escreva o nome do Aluno: ")

av1 = float(input("Insira a nota da primeira avaliação: "))
av2 = float(input("Insira a nota da segunda avaliação: "))
av3 = float(input("Insira a nota da terceira avaliação: "))
faltas = int(input("Quantas faltas o {} teve? ".format(aluno)))

media = (av1+av2+av3)/3

print("A média do aluno foi {:.1f}".format(media))
if faltas <= 17 and media >= 7.0:
    print("O aluno {} foi aprovado!".format(aluno))
elif faltas <= 17 and media >= 3.5 and media < 7.0:
    print("O aluno {} está de recuperação.".format(aluno))
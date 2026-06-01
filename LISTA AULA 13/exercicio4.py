"""
4. Escreva um programa que leia dois valores, tal que esses valores
representem um ponto no plano cartesiano, digamos, (𝑥; 𝑦). Em seguida,
informe no qual quadrante o ponto se encontra. Utilize o menor número de
condições possíveis.
"""

print("Informe dois valores do plano cartesiano")

x = int(input("Valor X: "))
y = int(input("Valor Y: "))

q0 = "eixo central ou na origem"
q1 = "1° Quadrante"
q2 = "2° Quadrante"
q3 = "3° Quadrante"
q4 = "4° Quadrante"

if x == 0 or y == 0:
    r = q0
if x > 0 and y > 0:
     r = q1
if x < 0 and y > 0:
    r = q2
if x < 0 and y < 0:
    r = q3
if x > 0 and y < 0:
    r = q4
print("O ponto no plano cartesiano está no {}".format(r))

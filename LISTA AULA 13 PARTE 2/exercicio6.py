"""
6. Pedra, Papel ou Tesoura
Crie um jogo de Pedra, Papel ou Tesoura entre o usuário e o computador.
O programa deve:
1. Solicitar a escolha do jogador:
 - pedra
 - papel
 - tesoura
2. Gerar aleatoriamente a escolha do computador.
3. Comparar as jogadas.
4. Mostrar:
 - escolha do jogador
 - escolha do computador
 - resultado da partida
Regras:
- Pedra ganha de tesoura.
- Tesoura ganha de papel.
- Papel ganha de pedra.
- Escolhas iguais resultam em empate.
Dica:
Pesquise como usar:
import random 
"""
import random
PEDRA = "Pedra"
PAPEL = "Papel"
TESOURA = "Tesoura"

print("PEDRA, PAPEL OU TESOURA\n")

print("1) PEDRA \n2) PAPEL \n3) TESOURA")

jogador = int(input("Entrada: "))
if 0 < jogador < 4:
    if jogador == 1:
        jogador = PEDRA
    elif jogador == 2:
        jogador = PAPEL
    else:
        jogador = TESOURA
    print(f"Jogador escolheu: {jogador}")
    computador = random.randint(1, 3)
    if computador == 1:
        computador = PEDRA
    elif computador == 2:
        computador = PAPEL
    elif computador == 3:
        computador = TESOURA
    print(f"Computador escolheu: {computador}")
    if (jogador == PEDRA and computador == TESOURA) or \
        (jogador == PAPEL and computador == PEDRA) or \
        (jogador == TESOURA and computador == PAPEL):
        print("JOGADOR VENCEU!")
    elif jogador == computador:
        print("EMPATE")
    else:
        print("COMPUTADOR VENCEU!")
else:
    print("Entrada Inválida.")
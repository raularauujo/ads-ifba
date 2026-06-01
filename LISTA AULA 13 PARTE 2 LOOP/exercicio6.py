
"""
6. Pedra, Papel ou Tesoura – Melhor de 5

Crie um jogo de Pedra, Papel ou Tesoura entre o usuário e o computador.

O programa deve:

Solicitar a escolha do jogador:
pedra
papel
tesoura
Gerar aleatoriamente a escolha do computador.
Comparar as jogadas.

Regras:

Pedra ganha de tesoura.
Tesoura ganha de papel.
Papel ganha de pedra.
Escolhas iguais resultam em empate.

O jogo deve acontecer em 5 rodadas.

Ao final mostrar:

vitórias do jogador;
vitórias do computador;
empates;
vencedor final.
"""
import random

rodada = 0
ponto_jogador = 0
ponto_computador = 0
empate = 0
PEDRA = "Pedra"
PAPEL = "Papel"
TESOURA = "Tesoura"

print("VENÇA O COMPUTADOR!"
      "\n1) PEDRA\n"
      "2) PAPEL\n"
      "3) TESOURA\n")
while rodada < 5:
    jogador = int(input("Entrada: "))
    rodada += 1
    if 0 < jogador < 4:
        if jogador == 1:
            jogador = PEDRA
        elif jogador == 2:
            jogador = PAPEL
        else:
            jogador = TESOURA
        computador = random.randint(1, 3)
        if computador == 1:
            computador = PEDRA
        elif computador == 2:
            computador = PAPEL
        else:
            computador = TESOURA
        print("="*30)
        print(f"\nJogador escolheu {jogador}\n"
              f"Computador escolheu {computador}\n")
        if (jogador == PEDRA and computador == TESOURA or \
            jogador == PAPEL and computador == PEDRA or \
            jogador == TESOURA and computador == PAPEL):
            print("Ponto do Jogador!")
            ponto_jogador += 1
        elif jogador == computador:
            print("Empate!")
            empate += 1
        else:
            print("Ponto do computador!")
            ponto_computador += 1    
    else:
        print("\nEntrada Inválida. Ponto do computador\n")
        ponto_computador += 1
    print("="*30)
print(
      f"\nPontos do jogador:{ponto_jogador}\n"
      f"Pontos do computador: {ponto_computador}\n"
      f"Empates: {empate}"
      )
print("="*30)
if ponto_jogador > ponto_computador:
    print("Vitória do Jogador!")
elif ponto_jogador == ponto_computador:
    print("Empate!")
else:
    print("Vitória do Computador!")
print("="*30)
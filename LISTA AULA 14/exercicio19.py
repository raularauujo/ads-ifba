"""
19. Um determinado material radioativo perde metade de sua massa a cada 50
segundos. Dada a massa inicial, em gramas, faça um programa que determine
o tempo necessário para que essa massa se torne menor do que 0,5 grama.
Mostre a massa inicial, a massa final e o tempo calculado em horas, minutos e
segundos (hh:mm:ss). Use a estrutura while.  
"""

massa_inicial = float(input("Informe a massa inicial do material (em gramas): "))

massa_atual = massa_inicial
tempo_total_segundos = 0

while massa_atual >= 0.5:
    massa_atual = massa_atual / 2
    tempo_total_segundos += 50

horas = tempo_total_segundos // 3600
resto_segundos = tempo_total_segundos % 3600
minutos = resto_segundos // 60
segundos = resto_segundos % 60

print("\n=== RESULTADO DO DECAIMENTO ===")
print(f"Massa Inicial: {massa_inicial:.2f} g")
print(f"Massa Final: {massa_atual:.4f} g")

print(f"Tempo Necessário: {horas:02d}:{minutos:02d}:{segundos:02d}")
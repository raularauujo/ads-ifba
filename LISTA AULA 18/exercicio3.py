"""
3. Sistema de monitoramento de velocidade: Um radar registrou as
velocidades de diversos veículos.
Armazene as velocidades em uma lista e informe:
 maior velocidade;
 menor velocidade;
 quantos veículos estavam acima do limite de 80 km/h.
"""

velocidades = []
acima_80 = 0
while True:
    registro = float(input('VELOCIDADE (KM/H): '))
    if registro == 0:
        break
    if registro > 80:
        acima_80 += 1
    velocidades.append(registro)
print(f'\nVelocidade máxima registrada: {max(velocidades)}\n'
      f'Velocidade mínima registrada: {min(velocidades)}\n'
      f'{acima_80} Veículos acima de 80km/h')
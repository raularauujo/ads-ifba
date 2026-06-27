"""
Shrek e o bolo
"""

grupo_shrek = 4
bolo = float(input("Qual o peso do bolo? "))
convidados = (int(input("Quantos convidados vão comparecer? ")))

divisao_bolo = grupo_shrek/bolo + (convidados if convidados > 0 else 0)

total_convidado = grupo_shrek + convidados

print("Teremos {} convidados e o bolo será dividido em {:.1f} partes.".format(total_convidado, divisao_bolo))
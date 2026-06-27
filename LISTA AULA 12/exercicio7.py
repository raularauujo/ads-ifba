"""
Vingadores
"""

print("Os vingadores estão em busca das joias para derrotar Thanos, informe o poder de cada um \ne o multiplicador de cada Jóia")

print("Todos os valores estão em unidades de energia arcana")

poder_hf = float(input("Informe o poder base do Homem de Ferro: "))
poder_ca = float(input("Informe o poder base do Capitão América: "))
poder_t = float(input("Informe o poder base do Thor: "))

joia_poder = float(input("Informe o multiplicador de poder da Jóia do Poder "))
joia_mente = float(input("Informe o multiplicador de poder da Jóia do Mente "))
joia_tempo = float(input("Informe o multiplicador de poder da Jóia do Tempo "))

thanos = float(input("Informe o poder do Thanos: "))

poder_f_hf = poder_hf*joia_poder
poder_f_ca = poder_ca*joia_mente
poder_f_t = poder_t*joia_tempo

soma_poder = poder_f_ca + poder_f_hf + poder_f_t
print("Os poderes somados dão: {}".format(soma_poder))

diferenca = soma_poder - thanos

print("A diferença de poder entre os vingadores e o Thanos é de: {}".format(diferenca))
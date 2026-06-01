"""
1. Caixa Eletrônico – Vários Saques

Crie um programa que simule um caixa eletrônico.

O programa deve:

Solicitar ao usuário vários valores de saque.
Verificar se cada valor informado é válido.

Regras:

O valor mínimo permitido para saque é R$10.
O valor máximo permitido para saque é R$1000.
O programa deve continuar solicitando valores até que o usuário digite 0.
Ao final, mostrar:
quantidade de saques válidos;
quantidade de saques inválidos;
valor total sacado.
"""
print("CAIXA ELETRÔNICO\nVALOR MÍNIMO: R$10 \nVALOR MÁXIMO: R$1000")

saque = float(input("Informe o valor do saque: "))
total_sacado = 0
contador_valido = 0
contador_invalido = 0

print("DIGITE 0 PARA ENCERRAR O PROGRAMA.")

while saque != 0:
    if 10 <= saque <= 1000:
        total_sacado += saque
        contador_valido += 1
    else:
        contador_invalido += 1
    saque = float(input("Informe o valor do saque: "))
else:
  print("\n" + "="*30)
print(
    f"SAQUES VÁLIDOS: {contador_valido}\n"
    f"SAQUES INVÁLIDOS: {contador_invalido}\n"
    f"VALOR TOTAL SACADO: R${total_sacado:.2f}"
)
print("="*30)
"""
5. Sistema de Senha – Tentativas

Crie um programa de verificação de senha.

O programa deve:

Solicitar uma senha.
Comparar com a senha correta.

Senha correta: python123

Regras:

O usuário terá no máximo 3 tentativas.
Se acertar antes disso, mostrar acesso permitido.
Se errar as 3 vezes, mostrar acesso bloqueado.

Ao final mostrar:

quantidade de tentativas realizadas.
"""

SENHA_CORRETA = "seasalt321"
LIMITE = 3
contador = 0

print("SISTEMA DE SENHA\n")

while contador < LIMITE:
    senha = input("\nSENHA: ")
    contador += 1
    if senha != SENHA_CORRETA:
        if contador < LIMITE:
            print("\nSenha Incorreta | Tente Novamente.")
    else:
        print("\nSenha Correta | Acesso Permitido.\n")
        break
else:
    print("\nAcesso bloqueado.\n")

print(f"Quantidade de tentativas: {contador}")
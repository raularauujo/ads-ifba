"""
5. Sistema de Senha
Crie um programa de verificação de senha.
O programa deve:
1. Solicitar uma senha ao usuário.
2. Comparar a senha digitada com a senha correta.
3. Informar se o acesso foi liberado ou não.
Senha correta:
python123
O programa deve mostrar:
- “Senha correta. Acesso permitido.”
- “Senha incorreta. Acesso negado.”
"""

print("SISTEMA DE SENHA")

SENHA_CORRETA = "seasalt321"

print("Para acessar o sistema informe uma senha válida")

senha = input("\nSENHA: \n")

if senha == SENHA_CORRETA:
    print("Senha correta. Acesso permitido.")
else:
    print("Senha Incorreta. Acesso Negado.")
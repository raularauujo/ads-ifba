"""
8. Verificador de Login com Nível
Crie um sistema simples de login.
O programa deve:
1. Solicitar:
 - login
 - senha
 - tipo de usuário
2. Verificar se as informações estão corretas.
3. Informar se o acesso foi permitido.
Considere:
Login correto: admin
Senha correta: 1234
Tipos de usuário permitidos:
- admin
- professor
- aluno
"""

LOGIN = "admin"
SENHA = "seasalt321"
USUARIO1 = "aluno"
USUARIO2 = "professor"
USUARIO3 = "admin"

print("LOGIN COM NÍVEL")
login = input("LOGIN: ")
if login == LOGIN:

    senha = input("SENHA: ")
    if senha == SENHA:
        usuario = input("USUARIO: ")
        if usuario == USUARIO1  or usuario == USUARIO2 or usuario == USUARIO3:
          print("ACESSO PERMITIDO.")  
        else:
            print("USUARIO INCORRETO. ACESSO NEGADO.")
    else:
        print("SENHA INCORRETA. ACESSO NEGADO.")
else:
    print("LOGIN INCORRETO. ACESSO NEGADO.") 
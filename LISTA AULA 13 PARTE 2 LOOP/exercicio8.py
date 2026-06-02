"""
8. Verificador de Login – Controle de Acesso

Crie um sistema simples de login.

Solicitar:

login
senha
tipo de usuário

Dados corretos:

login: admin
senha: 1234

Tipos permitidos:

admin
professor
aluno

Regras:

Permitir até 3 tentativas.
Encerrar quando o login for aceito ou quando acabar o número de tentativas.

Ao final mostrar:

quantidade de tentativas realizadas;
se o acesso foi permitido ou bloqueado.
"""

LOGIN_CORRETO = 'admin'
SENHA_CORRETA = '1234'

TIPO01 = 'admin'
TIPO02 = 'professor'
TIPO03 = 'aluno'

tentativa = 0
acesso = False

while acesso == False:
    if tentativa < 3:
        login = input(f"[{tentativa+1}/3 Tentativas] \nLOGIN: ")
        senha = input("SENHA: ")
        tipo = input("USUARIO: ")
        tentativa += 1 

        if login == LOGIN_CORRETO \
        and senha == SENHA_CORRETA \
        and (tipo == TIPO01 or tipo == TIPO02 or tipo == TIPO03):
            print("\nLogin aceito | Acesso Permitido!")
            acesso = True
        else:
            if tentativa <3:
                print("\nAcesso Negado | Tente Novamente\n")
    else:
        print("\nAcesso Bloqueado.\n")  
        break

print(f'Número de tentativas: {tentativa}')
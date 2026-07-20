"""
Esse algoritmo é para uma questão absurdamente gigante, ao ponto
de ser inviável colocar aqui, mas basicamente é um gerenciador
de grupo do projeto integrado do IFBA, aonde eu precisarei criar,
ler, atualizar e deletar elementos de uma matriz, que conterá os nomes
dos grupos, seus integrantes e as notas do projeto.
"""
#Fazendo esse código em plena 02:30 da manhã

projeto_integrador = []

while True:
    grupo_encontrado = False
    print('-='*30)
    print('GERENCIADOR DE PROJETOS INTEGRADOS - IFBA')
    print('\n1) CADASTRAR GRUPO\n'
          '2) LISTAR GRUPOS\n'
          '3) EXIBIR INTEGRANTES E NOTAS DO GRUPO\n'
          '4) ADICIONAR INTEGRANTE A GRUPO EXISTENTE\n'
          '5) MUDAR NOME DE UM INTEGRANTE\n'
          '6) ALTERAR NOTAS DE UM GRUPO\n'
          '7) REMOVER UM INTEGRANTE DE UM GRUPO\n'
          '8) DELETAR UM GRUPO\n'
          '9) EXIBIR GRUPO COM A MELHOR MÉDIA\n'
          '10) EXIBIR GRUPO COM A PIOR MÉDIA\n'
          '11) LISTAR TODOS OS INTEGRANTES DOS GRUPOS\n'
          '0) ENCERRAR PROGRAMA\n')
    print('-='*30)
    entrada = int(input('\nEntrada: '))

    if entrada == 0:
        break

    elif entrada == 1:
        novo_grupo = []
        nome_grupo = input('NOME DO GRUPO: ')
        novo_grupo.append(nome_grupo)
        novo_integrante = 'S'
        while novo_integrante == 'S':
            nome_integrante = input('NOME DO INTEGRANTE: ')
            novo_grupo.append(nome_integrante)
            novo_integrante = input('CADASTRAR NOVO INTEGRANTE? (s/n): ').upper()
        nota1 = float(input(f'NOTA 1 DO GRUPO [{nome_grupo}]: '))
        nota2 = float(input(f'NOTA 2 DO GRUPO [{nome_grupo}]: '))
        nota3 = float(input(f'NOTA 3 DO GRUPO [{nome_grupo}]: '))
        novo_grupo.append(nota1)
        novo_grupo.append(nota2)
        novo_grupo.append(nota3)
        projeto_integrador.append(novo_grupo)

    elif entrada == 2:
        for linha in projeto_integrador:
            print(f'\n{linha[0]}')

    elif entrada == 3:
        media = 0
        busca = input('GRUPO A SER BUSCADO: ')
        for linha in projeto_integrador:
            if linha[0].lower() == busca.lower():
                integrantes = linha[1:-3]
                notas = linha[-3:]
                media = sum(notas) / 3
                print(f'\nGRUPO: {linha[0]}')
                print(f'INTEGRANTES: {integrantes}')
                print(f'NOTAS: {notas}')
                print(f'MÉDIA DO GRUPO: {media:.2f}')
                grupo_encontrado = True
                break
        if not grupo_encontrado:
            print('Grupo não encontrado!')

    elif entrada == 4:
        busca = input('GRUPO A SER BUSCADO: ')
        for linha in projeto_integrador:
            if linha[0].lower() == busca.lower():
                novo_integrante_grupo = input('NOVO INTEGRANTE PRO GRUPO: ')
                linha.insert(-3, novo_integrante_grupo)
                print('Integrante adicionado!')
                grupo_encontrado = True
                break
        if not grupo_encontrado:
            print('Grupo não encontrado!')
#Fui dormir antes de continuar
    elif entrada == 5:
        busca = input('GRUPO A SER BUSCADO: ')
        for linha in projeto_integrador:
            if linha[0].lower() == busca.lower():
                integrante_nome = input('MUDAR O NOME DO INTEGRANTE: ')
                for i in range(1, len(linha) - 3):
                    if linha[i].lower() == integrante_nome.lower():
                        novo_nome = input('NOVO NOME: ')
                        linha[i] = novo_nome
                        print('Nome alterado!')
                        grupo_encontrado = True
                        break
        if not grupo_encontrado:
            print('Grupo não encontrado!')

    elif entrada == 6:
        busca = input('GRUPO A SER BUSCADO: ')
        for linha in projeto_integrador:
            if linha[0].lower() == busca.lower():
                nova_nota1 = float(input(f'NOTA 1 DO GRUPO [{linha[0]}]: '))
                nova_nota2 = float(input(f'NOTA 2 DO GRUPO [{linha[0]}]: '))
                nova_nota3 = float(input(f'NOTA 3 DO GRUPO [{linha[0]}]: '))
                linha[-3] = nova_nota1
                linha[-2] = nova_nota2
                linha[-1] = nova_nota3
                print('Notas alteradas!')
                grupo_encontrado = True
                break
        if not grupo_encontrado:
            print('Grupo não encontrado!')

    elif entrada == 7:
        busca = input('GRUPO A SER BUSCADO: ')
        for linha in projeto_integrador:
            if linha[0].lower() == busca.lower():
                remover_integrante = input('INTEGRANTE A SER REMOVIDO: ')
                for i in range(1, len(linha) - 3):
                    if linha[i].lower() == remover_integrante.lower():
                        del linha[i]
                        print('Integrante removido!')
                        grupo_encontrado = True
                        break
                if grupo_encontrado:
                    break
        if not grupo_encontrado:
            print('Grupo não encontrado!')

    elif entrada == 8:
        busca = input('GRUPO A SER REMOVIDO: ')
        for linha in projeto_integrador:
            if linha[0].lower() == busca.lower():
                projeto_integrador.remove(linha)
                print('Grupo removido!')
                grupo_encontrado = True
                break
        if not grupo_encontrado:
            print('Grupo não encontrado!')

    elif entrada == 9:
        melhor_grupo = ''
        maior_media = -1
        for linha in projeto_integrador:
            media_atual = (linha[-3] + linha[-2] + linha[-1]) / 3
            if media_atual > maior_media:
                maior_media = media_atual
                melhor_grupo = linha[0]
        print(f'\nMELHOR GRUPO: {melhor_grupo}\n'
              f'MÉDIA RESPECTIVA: {maior_media:.2f}\n')
    
    elif entrada == 10:
        pior_grupo = ''
        menor_media = 11
        for linha in projeto_integrador:
            media_atual = (linha[-3] + linha[-2] + linha[-1]) / 3
            if media_atual < menor_media:
                menor_media = media_atual
                pior_grupo = linha[0]
        print(f'\nPIOR GRUPO: {pior_grupo}\n'
              f'MÉDIA RESPECTIVA: {menor_media:.2f}\n')
    
    elif entrada == 11:
        for linha in projeto_integrador:
            print(f'\nGRUPO: {linha[0]}\n'
                  f'INTEGRANTES: {", ".join(linha[1:-3])}\n')
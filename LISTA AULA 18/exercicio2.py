"""
2. Controle de estoque: Uma loja deseja registrar a quantidade de produtos
existentes em estoque.
Após armazenar as quantidades de todos os produtos, informe:
 quantos produtos possuem menos de 10 unidades;
 quantos possuem estoque igual ou superior a 10 unidades;
 quantidade total de itens armazenados.
"""

estoque = []
mais_10 = 0
menos_10 = 0
total = 0
continuar = 's'
while continuar == 's':
    nome_produto = input('Informe o nome do produto: ')
    qtd_produto = int(input('Informe em unidades a qtd do produto: '))
    estoque.append(nome_produto)
    estoque.append(qtd_produto)
    if qtd_produto < 10:
        menos_10 += 1
    else:
        mais_10 += 1
    total += qtd_produto
    continuar = input('\nDeseja cadastrar um novo produto?(s/n) \n')

for i in range (0, len(estoque), 2):
    if i % 2 == 0:
        produto = estoque[i]
        qtd = estoque[i+1]
    print(f'PRODUTO: {produto} | QTD: {qtd}')

print(f"Produtos com menos de 10 unidades: {menos_10}")
print(f"Produtos com 10 ou mais unidades: {mais_10}")
print(f"Quantidade total de itens: {total}")
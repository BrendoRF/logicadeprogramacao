linhas = "#"*40
cabecalho = linhas + "\nCONTROLES DE ESTOQUE\n" + linhas
produto = "\ncomputador i7 16Gb Ram SSD 512Gb\n"
valor = 1850.90
quantidade = 3

exibir = cabecalho + produto
valortotal = valor * quantidade

print(exibir)
print(f"Valor: {valor:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Valor total: {valortotal:.2f}")
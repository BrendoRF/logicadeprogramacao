qtd = int(input("Quantidade de produtos: "))
cpd = 12

caixas = qtd // cpd
sobras = qtd % cpd

print("Caixas completas:", caixas)
print("Produtos restantes:", sobras)

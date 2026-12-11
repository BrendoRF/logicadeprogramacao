capacidade = 24 
quantidade = int(input("Quantidade de produtos: "))

caixa = quantidade // capacidade
sobra = quantidade % capacidade

print(f"Caixas completas: {caixa}")
print(f"Produtos restantes: {sobra}")
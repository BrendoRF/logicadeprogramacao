produto = input("Digite o nome do produto: ")
preco = float(input("digite o preço do produto: "))
desconto = float(input("Digite o desconto (%): "))

valor_desconto = preco * desconto / 100
total = preco - valor_desconto

print("\nRESUMO DA COMPRA")
print("produto:", produto)
print("Preço original: R$", preco)
print("Desconto: R$", valor_desconto)
print("Preço final: R$", total)

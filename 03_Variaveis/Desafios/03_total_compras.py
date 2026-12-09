p1 = input("Digite o nome do primeiro produto: ")
p2 = input("Digite o nome do segundo produto: ")
pr1 = float(input("Digite o preço do primeiro produto: "))
pr2 = float(input("Digite o preço do segundo produto: "))
total = pr1 + pr2

print("="*30, "\nSISTEMAS DE COMPRAS\n" ,"="*30)
print("\nNome do primeiro produto: ", p1)
print("Nome do segundo produto: ", p2)
print(f"Preço do primeiro produto: R${pr1:.2f}")
print(f"Preço do segundo produto: R${pr2:.2f}")

print("="*30, "\nRESUMO DE VENDAS\n","="*30)
print(f"Produto 1: {p1}\nPreço: R${pr1:.2f}")
print("-"*30, "\nProduto 2: ", p2)
print(f"Preço: R${pr2:.2f}")
print("-"*30,f"\nTotal da compra: {total:.2f}")
nome = input("Vendedor: ")
salario = float(input("Salário fixo: "))
vendas = float(input("Total de vendas: "))

taxa_comissao = 5

comissao = vendas * taxa_comissao / 100
remunaracao = salario + comissao

print(f"Vendedor: {nome}")
print(f"Comissão: R$ {comissao:.2f}")
print(f"Remuneração: R$ {remunaracao:.2f}")

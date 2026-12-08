nome = input("Digite o nome do funcionário: ")
salario = float(input("Digite o salário base: "))
bonus = float(input("Digite o bônus: "))
va = float(input("Digite o vale alimentação: "))
vt = float(input("Digite o vale transporte: "))
total = salario + bonus + va +vt

print("\nSALARIO TOTAL")
print("Salário base: R$", salario)
print("Bônus: R$", bonus)
print("Vale alimentação: R$", va)
print("Vale transporte: R$", vt)
print("Salário total: R$", total)

anterior = float(input("Faturamento anterior positivo: "))
atual = float(input("Faturamento atual: "))
diferenca = atual - anterior
variacao = (atual / anterior*100)-100
print(f"Diferença: R${diferenca:.2f}".replace(".",","))
print(f"Variação: {variacao:.2f}%".replace(".",","))
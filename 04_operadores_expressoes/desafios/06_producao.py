meta = int(input("Meta posistiva de produção: "))
manha = int(input("Produção de manhã: "))
tarde = int(input("Produção de tarde: "))
noite = int(input("Produção de noite: "))

ptotal = (manha + tarde + noite)
diferenca = meta - ptotal
percentual = ptotal / meta * 100

print(f"Produção total: {ptotal:.2f}")
print(f"Diferença: {diferenca:.2f}")
print(f"Atiginmento da meta: {percentual:.2f}")


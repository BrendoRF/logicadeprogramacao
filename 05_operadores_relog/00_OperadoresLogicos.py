v1 = float(input("Valor venda mês atual: "))
v2 = float(input("Valor venda mês anterior: "))
meta = 15000
res1 = (v1>meta) and (v2>=meta) #and duas verdadeiras
res2 = (v1>meta) or (v2>=meta) #or pelo menor uma verdadeira
res3 = not (v2>=meta) #negativa
res4 = not (v2>=meta) #negativa
res5 = not ((v1>meta) or (v2>=meta)) #negativa

print(f"{v1:.2f} e {v2:.2f} são >= a {meta:.2f} ?: {res1}")
print(f"{v1:.2f} ou {v2:.2f} são >= a {meta:.2f} ?: {res2}")
print(f"{v1:.2f} não é >- {meta:.2f} ?: {res3}")
print(f"{v2:.2f} não é >- {meta:.2f} ?: {res4}")
print(f"{v1:.2f} ou {v2:.2f} não atigiram a meta de {meta:.2f} ?: {res5}")


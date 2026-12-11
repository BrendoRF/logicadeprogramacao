valor = float(input("Digite um valor: "))
porcetagem = float(input("Digite um valor %: "))
calcular = (valor * porcetagem) / 100
p = porcetagem
print("="*40)
print("CÁLCULO PORCETAGEM")
print("="*40)
print(f"Valor da compra: R${valor:.2f}")
print(f"Porcetagem: {p:.2f}%")
print(f"Valor da multa: R${calcular:.2f}")
print(f"Total a pagar: R${calcular + valor:.2f}")

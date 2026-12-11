valor_hora = 8
taxa_fixa = 5

horas = float(input("Horas ultilizadas: "))
vhoras = horas * valor_hora
total = taxa_fixa + vhoras
print(f"Valor das horas: R$ {vhoras:.2f}")
print(f"Taxa fixa: {taxa_fixa:.2f}")
print(f"Total a pagar: R$ {total:.2f}")
print("="*30)
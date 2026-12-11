reserva = 10

largura = float(input("Largura: "))
comprimento = float(input("Comprimento: "))
preco_m2 = float(input("Preço por metro quadrado: "))

area = largura * comprimento
reservar = area * reserva /100
areatotal = area + reservar
precototal = preco_m2 * areatotal
print(f"Área da sala: {area:.2f}m²".replace(".",","))
print(f"Reserva: {reservar:.2f}m²".replace(".",","))
print(f"Área total: {areatotal:.2f}m²".replace(".",","))
print(f"Custo do material: R${precototal:.2f}".replace(".",","))

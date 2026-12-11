lg = float(input("Largura (m): "))
cpm = float(input("Comprimentro (m): "))
area = lg * cpm

prm = 2 * (lg + cpm)
dg = (lg ** 2 + cpm ** 2) ** 0.5

print(f"Área: {area:.2f} m²")
print(f"Perímetro: {prm:.2f} m")
print(f"Diagonal: {dg:.2f} m")



string = "wilkebrendo@gmail.com"
contar = len(string) #conta caracteres ou letras
posicaoini = string [0]
posicaofin = string [-1]
partestring = string [0:3]
maiuscula = string.upper()
minuscula = string.lower()
busca = input("Digite uma pesquisa na string por: ")
resultado = busca in string

print(f"A string: {string} possue {contar} letras")
print(f"A letra inicial: {posicaoini}")
print(f"A ultima letra: {posicaofin}")
print(f"As três primeiras letras: {partestring}")
print(f"A busca por {busca} é: {resultado}")




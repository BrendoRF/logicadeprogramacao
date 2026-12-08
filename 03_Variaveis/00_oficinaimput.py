#POR PADRÃO TODO INPUT É STRING
nome = input("Digite seu nome: ")
print(f"seja bem-vindo {nome}!")

#CONVERTENDO INPUT
#float(input("..."))
#int(input("..."))
valor1 = float(input("Digite o valor do produto: "))
quantidade = int(input("Digite a quantidade: "))
total = valor1 * quantidade 
print(total)

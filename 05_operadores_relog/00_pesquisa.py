frase = "Era uma vez uma rã ranziza e o sapo perneta"
pesquisa = input("Digite uma pesquisa: ")
pesquisa1 = frase.find(pesquisa)
pesquisa2 = pesquisa in frase

print(f"Frase {frase}")
print(f"Encontrou {pesquisa} na frase {pesquisa1}")
print(f"Encontrou {pesquisa} na frase {pesquisa2}")

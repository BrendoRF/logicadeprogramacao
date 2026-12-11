desconto_avista = 10
taxa_parcelamneto = 6

da = desconto_avista
tp = taxa_parcelamneto

valor = float(input("Valor da compra: "))
parcelas = int(input("Número positivo de parcelas: "))

pgtp = valor * tp / 100
pgda = valor * da / 100

pgparcelas = valor + pgtp
pgavista = valor - pgda
valorparcelas = pgparcelas / parcelas
print(f"Pagamento à vista: R${pgavista:.2f}")
print(f"Pagamento parcelado: R${pgparcelas:.2f}")
print(f"Valor da parcela:{parcelas} de R${valorparcelas:.2f}")


def contar_vogais(palavra):
    vogais = "aeiou"
    quantidade = 0

    for letra in palavra.lower():
        if letra in vogais:
            quantidade = quantidade + 1

    print("Total de vogais:", quantidade)


palavra = input("Digite uma palavra: ")

contar_vogais(palavra)

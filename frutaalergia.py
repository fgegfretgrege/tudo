
frutas = ["maçã", "banana", "uva", "morango", "abacaxi"]

alergias = []

alergias.append("morango")

for fruta in frutas:
    if fruta in alergias:
        print("Fruta encontrada na lista de alergias:", fruta)
    else:
        print("Fruta sem alergia:", fruta)

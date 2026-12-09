
import pandas as pd

# Criando os dados das pessoas
dados = {
    "Nome": [
        "João",
        "Marta",
        "Ary",
        "Matheus",
        "Michele",
        "Ana",
        "Pedro"
    ],
    "Idade": [51, 37, 23, 24, 33, 29, 40],
    "Cidade": [
        "Recife",
        "Recife",
        "Recife",
        "Salvador",
        "Salvador",
        "São Paulo",
        "Manaus"
    ]
}

# Criando o DataFrame
df = pd.DataFrame(dados)

# Exibindo todos os dados
print("=== TODOS OS MORADORES ===")
print(df)

# Filtrando apenas os moradores de Recife
recife = df[df["Cidade"] == "Recife"]

# Exibindo o resultado do filtro
print("\n=== MORADORES DE RECIFE ===")
print(recife)

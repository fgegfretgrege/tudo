
import pandas as pd

dados = {
    "Nome": ["João", "Maria", "Pedro", "Ana", "Carlos", "Julia", "Lucas"],
    "Idade": [25, 30, 22, 28, 35, 19, 40],
    "Cidade": ["Recife", "Recife", "Salvador", "Recife", "Salvador", "São Paulo", "Manaus"]
}

tabela = pd.DataFrame(dados)

print(tabela)

print(tabela[tabela["Cidade"] == "Recife"])

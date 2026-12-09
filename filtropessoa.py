
import pandas as pd

# Carregando o arquivo CSV
df = pd.read_csv("dados_ficticios (1).csv")

# 1. Filtrar pessoas com idade maior que 40 anos
maior_40 = df[df["idade"] > 40]

print("\n=== PESSOAS COM IDADE MAIOR QUE 40 ANOS ===")
print(maior_40[["nome", "idade", "renda"]])


# 2. Filtrar pessoas com renda maior que R$ 5.000
renda_5000 = df[df["renda"] > 5000]

print("\n=== PESSOAS COM RENDA MAIOR QUE R$ 5.000 ===")
print(renda_5000[["nome", "idade", "renda"]])


# 3. Filtrar pessoas com renda maior que R$ 15.000
renda_15000 = df[df["renda"] > 15000]

print("\n=== PESSOAS COM RENDA MAIOR QUE R$ 15.000 ===")
print(renda_15000[["nome", "idade", "renda"]])


# Exibindo a quantidade de pessoas em cada filtro
print("\n=== RESUMO DOS FILTROS ===")
print("Idade maior que 40:", len(maior_40))
print("Renda maior que R$ 5.000:", len(renda_5000))
print("Renda maior que R$ 15.000:", len(renda_15000))

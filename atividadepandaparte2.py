import pandas as pd

df = pd.read_csv("dados_ficticios.csv")

print("IDADE MAIOR QUE 40:")
print(df[df["idade"] > 40])

print("RENDA MAIOR QUE 5 MIL:")
print(df[df["renda"] > 5000])

print("RENDA MAIOR QUE 15 MIL:")
print(df[df["renda"] > 15000])
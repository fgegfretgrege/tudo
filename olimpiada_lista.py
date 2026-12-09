
# Função para verificar o grupo do aluno
def verificar_grupo(matricula):
    if matricula % 2 == 0:
        return "VOCÊ ESTÁ NO TIME AZUL"
    else:
        return "VOCÊ ESTÁ NO TIME AMARELO"


# Criando uma lista vazia
matriculas = []

# Recebendo 5 números de matrícula
while len(matriculas) < 5:
    try:
        numero = int(input("Digite o número da matrícula: "))
        matriculas.append(numero)

    except ValueError:
        print("Entrada inválida! Digite apenas números inteiros.")

# Percorrendo a lista e verificando cada matrícula
print("\n--- RESULTADO DA OLIMPÍADA ---")

for matricula in matriculas:
    grupo = verificar_grupo(matricula)
    print(f"Matrícula {matricula}: {grupo}")

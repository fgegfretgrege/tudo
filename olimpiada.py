
# Função para verificar se a matrícula é par ou ímpar
def verificar_grupo(matricula):

    if matricula % 2 == 0:
        return "VOCÊ ESTÁ NO TIME AZUL"
    else:
        return "VOCÊ ESTÁ NO TIME AMARELO"


# Solicita o número da matrícula ao usuário
matricula = int(input("Digite o número da sua matrícula: "))

# Exibe o grupo correspondente
print(verificar_grupo(matricula))


import os

# Criando uma lista de dados
dados = [
    "Nome: Ana",
    "Idade: 25 anos",
    "Cidade: São Paulo",
    "Curso: Python",
    "Linguagem: Programação"
]

# Criando uma nova pasta
nome_pasta = "arquivos_os"
os.makedirs(nome_pasta, exist_ok=True)

# Definindo o caminho do arquivo
caminho_arquivo = os.path.join(nome_pasta, "dados.txt")

# Criando e escrevendo no arquivo TXT
with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
    for item in dados:
        arquivo.write(item + "\n")

# Exibindo informações do sistema
print("Pasta criada:", os.path.abspath(nome_pasta))
print("Arquivo salvo:", os.path.abspath(caminho_arquivo))

# Verificando se o arquivo existe
print("O arquivo existe?", os.path.exists(caminho_arquivo))

# Lendo o conteúdo do arquivo
with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
    print("\nConteúdo do arquivo:")
    print(arquivo.read())

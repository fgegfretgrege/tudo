from faker import Faker
import random
import csv

fake = Faker("pt_BR")


def criar_persona():
    """Cria e retorna uma persona com nome, idade e cidade."""
    return {
        "nome": fake.name(),
        "idade": random.randint(18, 60),
        "cidade": fake.city()
    }


def salvar_personas_csv(personas, nome_arquivo="personas.csv"):
    """Salva uma lista de personas em um arquivo CSV."""
    with open(nome_arquivo, "w", newline="", encoding="utf-8-sig") as arquivo:
        campos = ["nome", "idade", "cidade"]
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(personas)


def main():
    # Cria 10 personas
    personas = [criar_persona() for _ in range(10)]

    # Exibe as personas no terminal
    print("===== PERSONAS GERADAS =====")
    for numero, persona in enumerate(personas, start=1):
        print(
            f"{numero}. Nome: {persona['nome']} | "
            f"Idade: {persona['idade']} | Cidade: {persona['cidade']}"
        )

    # Salva os dados no CSV
    salvar_personas_csv(personas)
    print("\nArquivo personas.csv criado com sucesso!")


if __name__ == "__main__":
    main()

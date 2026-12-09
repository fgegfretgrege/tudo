
from faker import Faker
import random

# Inicializando o Faker em português
fake = Faker("pt_BR")

# Criando uma persona
nome = fake.name()
idade = random.randint(18, 60)
cidade = fake.city()

# Exibindo os dados da persona
print("===== PERSONA GERADA =====")
print("Nome:", nome)
print("Idade:", idade, "anos")
print("Cidade:", cidade)

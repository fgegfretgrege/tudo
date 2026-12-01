
from faker import Faker

# Criando o Faker em português
fake = Faker('pt_BR')

# Criando uma persona
nome = fake.name()
idade = fake.random_int(min=18, max=80)
cidade = fake.city()

# Mostrando os dados
print("Nome:", nome)
print("Idade:", idade)
print("Cidade:", cidade)

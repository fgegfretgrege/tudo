
import re

# Função para validar o CEP
def validar_cep(cep):
    cep_limpo = re.sub(r"[-. ]", "", cep)
    if re.fullmatch(r"\d{8}", cep_limpo):
        return cep_limpo
    return None


# Função para verificar o frete grátis
def verificar_frete(cep):
    cep = validar_cep(cep)

    if cep is None:
        return "CEP INVÁLIDO! Digite um CEP com 8 números."

    prefixo = int(cep[:5])

    # Região Norte
    if (66000 <= prefixo <= 69999 or
            76800 <= prefixo <= 77999):
        return "PARABÉNS! VOCÊ TEM FRETE GRÁTIS!"

    # Região Nordeste
    elif 40000 <= prefixo <= 65999:
        return "PARABÉNS! VOCÊ TEM FRETE GRÁTIS!"

    # Demais regiões
    else:
        return "CEP identificado. FRETE PAGO."


# Programa principal
print("=== LOJA DO JOGA JUNTO ===")

cep_usuario = input("Digite seu CEP: ")

resultado = verificar_frete(cep_usuario)

print(resultado)

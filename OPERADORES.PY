
# # Definimos o valor da compra antes de fazer a verificação
# valor = float(input("Digite o valor da compra: "))

# # Estrutura condicional para calcular o desconto
# if valor > 500:
#     desconto = valor * 0.15
#     valorfinal = valor - desconto
# elif valor > 200:
#     desconto = valor * 0.10
#     valorfinal = valor - desconto
# else:
#     valorfinal = valor

# # Exibição do resultado
# print(f"O valor original R$ {valor:.2f}, e Valor final: R$ {valorfinal:.2f}")

# Pedimos para o usuário digitar um número inteiro
numero = int(input("Digite um número inteiro: "))

# Verificamos se o resto da divisão por 2 é igual a zero
if numero % 2 == 0:
    resultado = "PAR"
else:
    resultado = "ÍMPAR"

# Exibimos o resultado
print(f"O número {numero} é {resultado}.")
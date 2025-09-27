# Atividade 08

# Peça ao usuário:
# Nome
# Ano de nascimento
# Calcule sua idade aproximada e mostre a mensagem:
# ___, você tem ___ anos.


nome = input("Digite seu nome: ")
ano_nasc = int(input("Digite seu ano de nascimento: "))
ano_atual = 2025
idade = ano_atual - ano_nasc
print(f"{nome}, você tem {idade} anos.")

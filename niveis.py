"""
Classificador de Nível de Herói
Baseado na quantidade de experiência (XP)
"""

print("=" * 50)
print("CLASSIFICADOR DE NÍVEL DE HERÓI")
print("=" * 50)

# Variáveis para armazenar os dados do herói
nome = input("Digite o nome do herói: ")

# Laço de repetição para garantir entrada válida de XP
while True:
    try:
        xp = int(input("Digite a quantidade de experiência (XP) do herói: "))
        if xp < 0:
            print("Erro: A experiência não pode ser negativa. Tente novamente.")
            continue
        break
    except ValueError:
        print("Erro: Digite um número inteiro válido. Tente novamente.")

# Variável para armazenar o nível
nivel = ""

# Estrutura de decisão para classificar o herói
if xp < 1000:
    nivel = "Ferro"
elif 1001 <= xp <= 2000:
    nivel = "Bronze"
elif 2001 <= xp <= 5000:
    nivel = "Prata"
elif 5001 <= xp <= 7000:
    nivel = "Ouro"
elif 7001 <= xp <= 8000:
    nivel = "Platina"
elif 8001 <= xp <= 9000:
    nivel = "Ascendente"
elif 9001 <= xp <= 10000:
    nivel = "Imortal"
else:  # xp >= 10001
    nivel = "Radiante"

# Exibe o resultado final
print("\n" + "=" * 50)
print(f"O Herói {nome} está no nível de {nivel}")
print("=" * 50)

# Exibe informações adicionais
print(f"\nResumo:")
print(f"Nome: {nome}")
print(f"Experiência: {xp} XP")
print(f"Nível: {nivel}")
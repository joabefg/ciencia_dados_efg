"""
# Enquanto: While / break: sai da repetição
lista_aluno = []
while True:
    aluno = input("Digite o aluno:")
    if aluno == "sair":
        break
    lista_aluno.append(aluno.capitalize())
    print(lista_aluno)

# continue - imprimir apenas os ímpares
while True:
    numero = int(input("Digite um número"))
    if numero == 0:
        break
    # numero / 2
    # o que sobrar compara com 0
    if numero % 2 == 0:
        continue
    print(numero, " é impar")
"""
# iteração - for
palavra = 'paralelepípedo' # 14
for letra in palavra:
    if letra == 'd':
        break
    if letra == 'l':
        continue
    print(letra)

# import
import random
soma = 0
for dado in range(0,3):
    soma += random.randint(1,6)
if soma < 6:
    print("falha")
elif soma >= 6 and soma <= 12:
    print("sucesso")
else:
    print("critico")

# dungeon
itens = [
    "espada","poção","escudo","cajado",
    "mapa", "armadura", "tesouro","nada",
    "é um mímico","poção duvidosa"
]
random.shuffle(itens)
escolha = int(input("escolha 0-9:"))
print(itens[escolha])
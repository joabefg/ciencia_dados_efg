lista  = []
dicionario = {}
girias = {
    "gambiarra": "solução improvisada",
    "treta": "confusão"
}
alimentos = dict(goiaba="fruta", abobora="legume", feijao="grao")

capitais = {
    "Brasil": "Brasília",
    "Rússia": "Moscou",
    "Itália": "Roma"
}
print(capitais["Brasil"])
# Adicionar
capitais["China"] = "Xangai"
# Alterar
capitais["China"] = "Pequim"
# Imprimir tudo
print(capitais)
# Apagar
del capitais["Itália"]
# Pegar item inexistente
# print(capitais["India"])
print(capitais.get("India"))
# listas
paises = capitais.keys()
cidades = capitais.values()
print(paises)
print(cidades)
# iterar - percorre
for pais in capitais:
    print("Bem vindo a ", pais)
for pais, cidade in capitais.items():
    print(cidade,  " é a capital de ", pais)

npc = {
    "nome": "Ferreiro",
    "fala": "Precisa de arma ou escudo?",
    "itens": {
        "espada": 100,
        "escudo": 80
    }
}

# Crie um dicionário contendo sua ficha de personagem, 
# com nome, raça, classe, nível, arma, ouro
# O dicionário deve ter um subdicionário com seus atributos:
# vida, magia, defesa, ataque e sorte
# cada atributo terá um valor de 1 a 5 
# mas o total deve ser no máximo 18 pontos
ficha_personagem = {
    "nome": "Joab",
    "raça": "Humano",
    "classe": "Druida",
    "Nível": 120,
    "Arma": "Machado",
    "Ouro": 5,
    "atributos": {
        "vida": 4,
        "magia": 5,
        "defesa": 4,
        "ataque": 0,
        "sorte": 5
    }
 }
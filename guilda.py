guilda = []
vidas = []

for i in range(3):
    nome = input("Nome do membro: ")
    guilda.append(nome)
    vida = int(input("Vida do membro: "))
    vidas.append(vida)

for membro in guilda:
    print(membro, "está pronto!")

total = 0
for vida in vidas:
    total = total + vida

print("Total de vida:", total)
print("Média de vida:", total / len(vidas))
print("Maior vida:", max(vidas))
print("Menor vida:", min(vidas))

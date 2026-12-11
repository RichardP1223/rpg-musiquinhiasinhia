guilda = ["Kael", "Thora", "Lyra"]
for membro in guilda:
    print(membro, "está pronto!")

    guilda = []        
for i in range(3):
    nome = input("Nome do membro: ")
    guilda.append(nome)
print(guilda)

vidas = [20, 12, 16]
total = 0
for vida in vidas:
    total = total + vida
print("Total:", total)
print("Média:", total / len(vidas))
print(sum(vidas))
print(max(vidas))
print(min(vidas))

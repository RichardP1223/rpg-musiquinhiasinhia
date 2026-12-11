from personagens import Personagem

class Guilda:
    def __init__(self):
        self.membros = []

    def adicionar_membro(self, personagem):
        
        if len(self.membros) < 3:
            self.membros.append(personagem)
            print(personagem.nome, "entrou na guilda!")
        else:
            print("A guilda já está cheia (máximo 3 membros)!")

    def mostrar_guilda(self):
        for membro in self.membros:
            print(membro)

    def tem_vivos(self):
        for membro in self.membros:
            if membro.esta_vivo():
                return True
        return False


class Inimigo(Personagem):
    def __init__(self, nome, vida, ataque):
        super().__init__(nome, vida, ataque)

    def contra_atacar(self, alvo):
        print(self.nome, "contra-ataca", alvo.nome, "!")
        self.atacar(alvo)

#Lara Giovana

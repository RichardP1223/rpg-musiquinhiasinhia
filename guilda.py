from personagens import Personagem

class Guilda:
    def __init__(self):
        self.membros = []

    def adicionar_membro(self, personagem):
        # Regra: limite de 3 membros na guilda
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
            if membro.esta_vivo():  # ou verifique o atributo de vida do Papel A
                return True
        return False


class Inimigo(Personagem):
    def __init__(self, nome, vida, ataque):
        super().__init__(nome, vida, ataque)

    def contra_atacar(self, alvo):
        print(self.nome, "contra-ataca", alvo.nome, "!")
        self.atacar(alvo)

class guilda: 
    def __init__(self):
        self._membro = []
    def adicionar_membro(self, personagem):
     "Adiciona um personagem á guilda"
     self._membros.append(personagem)
    def esta_viva(self):
     "Verifica se ainda há alguém vivo na guila"
     for membro in self._membros:
        if membro.vida > 0:
           return True
        return False
    def fazer_ataque(self, inimigo):
     "Todos os membros vivos atacam o inimigo"
     for membro in self._membros:
       if membro.vida > 0:
         membro.atacar(inimigo)
    def listar_membros(self):
     "mostra todos os membros e suas vidas"
     print("\n Membros da Guilda:")
     for i, membro in enumerate(self._membros, 1):

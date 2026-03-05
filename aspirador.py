import random


class Ambiente:
    def __init__(self):
        self.grade = [[random.randint(0, 1) for _ in range(2)] for _ in range(2)]
        self.posicao_agente = [0, 0]

    def perceber(self):
        x, y = self.posicao_agente
        return {"posicao": (x, y), "sujo": self.grade[x][y] == 1}

    def executar(self, acao):
        x, y = self.posicao_agente

        if acao == "ASPIRAR":
            self.grade[x][y] = 0  

        elif acao == "CIMA":
            if x > 0:
                self.posicao_agente = [x - 1, y]

        elif acao == "BAIXO":
            if x < 1:
                self.posicao_agente = [x + 1, y]

        elif acao == "ESQUERDA":
            if y > 0:
                self.posicao_agente = [x, y - 1]

        elif acao == "DIREITA":
            if y < 1:
                self.posicao_agente = [x, y + 1]


class AgenteAspirador:
    def decidir(self, percepcao):
        
        if percepcao["sujo"]:
            return "ASPIRAR"

        
        return random.choice(["CIMA", "BAIXO", "ESQUERDA", "DIREITA"])


def imprimir_estado(ambiente, passo, acao, percepcao):
    print(f"\nPasso {passo}")
    print(f"Percepção: posicao={percepcao['posicao']} sujo={percepcao['sujo']}")
    print(f"Ação: {acao}")
    print("Grade (0=limpo, 1=sujo):")
    for i in range(2):
        print(ambiente.grade[i])
    print(f"Posição agente: {ambiente.posicao_agente}")


if __name__ == "__main__":
    ambiente = Ambiente()
    agente = AgenteAspirador()

    
    for passo in range(1, 11):
        percepcao = ambiente.perceber()
        acao = agente.decidir(percepcao)
        ambiente.executar(acao)
        imprimir_estado(ambiente, passo, acao, percepcao)

    print("\nFim.")
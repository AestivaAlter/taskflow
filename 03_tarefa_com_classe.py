"""Semana 1 — Script 3: tarefa como classe.

Treina: orientação a objetos — classe, __init__, métodos e uma lista
de objetos em vez de uma lista de dicionários. É o mesmo gerenciador
dos scripts 1 e 2, agora organizado como o TaskFlow vai ser.
"""


class Tarefa:
    def __init__(self, titulo, prazo=None):
        self.titulo = titulo
        self.prazo = prazo
        self.concluida = False

    def concluir(self):
        self.concluida = True

    def __str__(self):
        marca = "[x]" if self.concluida else "[ ]"
        prazo = f" (prazo: {self.prazo})" if self.prazo else ""
        return f"{marca} {self.titulo}{prazo}"


class GerenciadorDeTarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar(self, titulo, prazo=None):
        self.tarefas.append(Tarefa(titulo, prazo))

    def concluir(self, titulo):
        for tarefa in self.tarefas:
            if tarefa.titulo == titulo:
                tarefa.concluir()
                return True
        return False

    def remover(self, titulo):
        for tarefa in self.tarefas:
            if tarefa.titulo == titulo:
                self.tarefas.remove(tarefa)
                return True
        return False

    def pendentes(self):
        return [tarefa for tarefa in self.tarefas if not tarefa.concluida]

    def concluidas(self):
        return [tarefa for tarefa in self.tarefas if tarefa.concluida]

    def listar(self):
        for tarefa in self.tarefas:
            print(tarefa)


def main():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Instalar o Python e o VS Code", "05/12/2026")
    gerenciador.adicionar("Criar o repositório taskflow", "06/12/2026")
    gerenciador.adicionar("Fazer o primeiro commit")
    gerenciador.concluir("Instalar o Python e o VS Code")
    gerenciador.concluir("Criar o repositório taskflow")
    gerenciador.concluir("Fazer o primeiro commit")

    print("Minhas tarefas:")
    gerenciador.listar()


if __name__ == "__main__":
    main()

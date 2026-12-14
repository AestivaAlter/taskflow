"""Semana 1 — Script 1: lista de tarefas.

Treina: funções, listas, dicionários e salvar/ler um arquivo JSON.
Cada tarefa é um dicionário: {"titulo": ..., "concluida": True/False}.
"""

import json

ARQUIVO = "tarefas.json"


def criar_tarefa(titulo, prazo=None):
    """Cria uma tarefa nova, ainda não concluída. O prazo é opcional."""
    return {"titulo": titulo, "prazo": prazo, "concluida": False}


def adicionar(tarefas, titulo):
    tarefas.append(criar_tarefa(titulo))


def concluir(tarefas, titulo):
    """Marca a primeira tarefa com esse título como concluída."""
    for tarefa in tarefas:
        if tarefa["titulo"] == titulo:
            tarefa["concluida"] = True
            return True
    return False


def listar(tarefas):
    for tarefa in tarefas:
        marca = "[x]" if tarefa["concluida"] else "[ ]"
        print(f"{marca} {tarefa['titulo']}")


def salvar(tarefas, caminho=ARQUIVO):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)


def carregar(caminho=ARQUIVO):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def main():
    tarefas = carregar()
    if not tarefas:
        adicionar(tarefas, "Instalar o Python e o VS Code")
        adicionar(tarefas, "Criar o repositório taskflow no GitHub")
        adicionar(tarefas, "Fazer o primeiro commit")
    concluir(tarefas, "Instalar o Python e o VS Code")
    concluir(tarefas, "Criar o repositório taskflow no GitHub")

    print("Minhas tarefas:")
    listar(tarefas)

    salvar(tarefas)
    print(f"\nSalvo em {ARQUIVO}. Rode de novo e veja que carregar() lê o arquivo:")
    print(carregar())


if __name__ == "__main__":
    main()

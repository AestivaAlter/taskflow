"""Semana 1 — Script 2: filtros e prazos.

Treina: filtrar listas, trabalhar com datas e calcular estatísticas.
Reaproveita o formato de tarefa do script 1 e acrescenta "prazo".
"""

from datetime import date

HOJE = date(2026, 12, 5)


def criar_tarefa(titulo, prazo):
    return {"titulo": titulo, "prazo": prazo, "concluida": False}


def pendentes(tarefas):
    return [t for t in tarefas if not t["concluida"]]


def concluidas(tarefas):
    return [t for t in tarefas if t["concluida"]]


def atrasadas(tarefas, hoje=HOJE):
    """Pendentes cujo prazo já passou."""
    return [t for t in pendentes(tarefas) if t["prazo"] < hoje]


def resumo(tarefas):
    total = len(tarefas)
    feitas = len(concluidas(tarefas))
    return f"{feitas}/{total} concluídas · {len(atrasadas(tarefas))} atrasada(s)"


def main():
    tarefas = [
        criar_tarefa("Instalar o Python", date(2026, 12, 5)),
        criar_tarefa("Criar o repositório taskflow", date(2026, 12, 6)),
        criar_tarefa("Revisar lógica de programação", date(2026, 12, 4)),
    ]
    tarefas[0]["concluida"] = True
    tarefas[1]["concluida"] = True
    tarefas[2]["concluida"] = True

    print("Resumo:", resumo(tarefas))
    print("\nPendentes:")
    for tarefa in pendentes(tarefas):
        print(f" - {tarefa['titulo']} (prazo: {tarefa['prazo']})")
    print("\nAtrasadas:")
    for tarefa in atrasadas(tarefas):
        print(f" - {tarefa['titulo']} (prazo: {tarefa['prazo']})")


if __name__ == "__main__":
    main()

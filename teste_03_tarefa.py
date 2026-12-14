"""Semana 2 — primeiro teste do TaskFlow (rascunho preparado em 11/12/2026).

Testa só o que o Felipe já explicou no Dia 2: GerenciadorDeTarefas de
03_tarefa_com_classe.py — adicionar, concluir uma tarefa que existe e
tentar concluir uma que não existe. Sem instalar nada: são só asserts
do Python. Para rodar, na mesma pasta dos scripts da Semana 1:

    python teste_03_tarefa.py

Se aparecer "3 testes passaram", está tudo certo.
"""

from importlib.util import spec_from_file_location, module_from_spec

spec = spec_from_file_location(
    "tarefa_com_classe", "03_tarefa_com_classe.py"
)
modulo = module_from_spec(spec)
spec.loader.exec_module(modulo)

GerenciadorDeTarefas = modulo.GerenciadorDeTarefas


def test_adicionar_deixa_a_tarefa_pendente():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Estudar Python 1 hora")
    assert len(gerenciador.tarefas) == 1
    assert gerenciador.tarefas[0].titulo == "Estudar Python 1 hora"
    assert gerenciador.tarefas[0].concluida is False


def test_concluir_marca_a_tarefa():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Estudar Python 1 hora")
    assert gerenciador.concluir("Estudar Python 1 hora") is True
    assert gerenciador.tarefas[0].concluida is True


def test_concluir_tarefa_inexistente_retorna_false():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Estudar Python 1 hora")
    assert gerenciador.concluir("Tarefa que não existe") is False
    assert gerenciador.tarefas[0].concluida is False

def test_remover_apaga_a_tarefa():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Estudar Python 1 hora")
    assert gerenciador.remover("Estudar Python 1 hora") is True
    assert len(gerenciador.tarefas) == 0

def test_pendentes_retorna_so_as_nao_concluidas():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Tarefa A")
    gerenciador.adicionar("Tarefa B")
    gerenciador.concluir("Tarefa A")
    pendentes = gerenciador.pendentes()
    assert len(pendentes) == 1
    assert pendentes[0].titulo == "Tarefa B"

def test_concluidas_retorna_so_as_concluidas():
    gerenciador = GerenciadorDeTarefas()
    gerenciador.adicionar("Tarefa A")
    gerenciador.adicionar("Tarefa B")
    gerenciador.concluir("Tarefa A")
    concluidas = gerenciador.concluidas()
    assert len(concluidas) == 1
    assert concluidas[0].titulo == "Tarefa A"


if __name__ == "__main__":
    test_adicionar_deixa_a_tarefa_pendente()
    test_concluir_marca_a_tarefa()
    test_concluir_tarefa_inexistente_retorna_false()
    test_remover_apaga_a_tarefa()
    test_pendentes_retorna_so_as_nao_concluidas()
    test_concluidas_retorna_so_as_concluidas()
    print("6 testes passaram")


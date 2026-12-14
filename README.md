# TaskFlow

Gerenciador de tarefas pessoal em Python, meu primeiro projeto de portfólio
na transição de carreira para desenvolvimento de software.

## Estado atual

Em desenvolvimento. Hoje o projeto é formado por scripts em Python puro:

- `01_lista_de_tarefas.py` — cria, conclui e lista tarefas, salvando e
  carregando os dados em JSON
- `02_filtros_e_prazos.py` — filtros por tarefas pendentes, concluídas e
  atrasadas, usando a data real
- `03_tarefa_com_classe.py` — o gerenciador reescrito com classes
  (`Tarefa` e `GerenciadorDeTarefas`), com adicionar, concluir, remover
  e listar pendentes
- `teste_03_tarefa.py` — testes automatizados do gerenciador, só com
  `assert` do Python, sem instalar nada

## Como rodar

Na pasta do projeto:

```bash
python 01_lista_de_tarefas.py
python teste_03_tarefa.py
```

## Próximos passos

- Transformar o gerenciador numa API com FastAPI
- Guardar os dados em banco de dados (SQLite, depois PostgreSQL)
- Front-end simples em HTML, CSS e JavaScript, com login de usuário

## Tecnologias

Python · Git e GitHub

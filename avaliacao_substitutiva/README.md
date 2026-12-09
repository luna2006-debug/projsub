# Avaliação Substitutiva – Projeto Integrador 1

Integração entre Python, PostgreSQL e Docker utilizando o banco `escola` e a tabela `alunos`.

## Estrutura

```text
avaliacao_substitutiva/
├── compose.yaml
├── Dockerfile
├── requirements.txt
├── cadastro.py
├── consulta.py
└── README.md
```

## Execução

1. Inicialização do banco de dados:
```bash
docker compose up -d db
```

2. Criação da tabela e inserção dos dados:
```bash
docker compose run --rm python python cadastro.py
```

3. Consulta dos dados:
```bash
docker compose run --rm python python consulta.py
```

## Reiniciar o banco do zero (opcional)

```bash
docker compose down -v
```

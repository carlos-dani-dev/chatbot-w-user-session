# Chatbot com autenticação de sessão de usuário

Este repositório contém um chatbot leve com suporte a sessões de usuário, endpoints HTTP e integração com LLMs. O objetivo é fornecer uma base para desenvolvimento local, teste e execução em Docker.

## Principais funcionalidades

- Gerenciamento de sessão por usuário
- Endpoints HTTP para autenticação e envio/recebimento de mensagens
- Integração com provedores de LLM (arquivo `chatbot/llm.py`)
- Estrutura preparada para execução local e via Docker (dev e prod)

## Estrutura do repositório

- `chatbot/` — código da aplicação Python
	- `main.py` — ponto de entrada do aplicativo
	- `app.py`, `auth.py`, `database.py`, `llm.py`, `models.py`, `schema.py` — módulos do app
	- `routes/` — rotas API (`auth.py`, `message.py`, `session.py`)
- `web/` — páginas estáticas de front-end (HTML para chat e auth)
- `docker-compose.yml`, `docker-compose.dev.yml` — orquestração Docker
- `Dockerfile`, `Dockerfile.prod` — imagens para containerização
- `pyproject.toml` — metadados e dependências do Python
- `tests/` — testes automatizados (ex.: `test_smoke.py`)

## Requisitos

- Python 3.8+ (recomenda-se 3.11)
- Docker & Docker Compose (para execução em container)

## Variáveis de ambiente importantes

Configure via arquivo `.env` ou no ambiente do container:

- `DATABASE_URL` — URL de conexão com o banco de dados
- `SECRET_KEY` — chave secreta da aplicação
- `OPENAI_API_KEY` (ou similar) — chave para o provedor LLM usado em `chatbot/llm.py`

Observação: verifique `chatbot/database.py` e `chatbot/llm.py` para outras variáveis específicas.

## Execução — Desenvolvimento (com Docker)

1. Subir serviços em modo desenvolvimento (recarregamento possível):

```bash
docker-compose -f docker-compose.dev.yml up --build
```

2. Acesse a aplicação no navegador conforme saída do compose (por exemplo `http://localhost:8000`).

## Execução — Produção (Docker)

```bash
docker-compose up --build -d
```

## Execução — Local (sem Docker)

1. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instale o pacote localmente:

```bash
python -m pip install -e .
```

3. Inicie a aplicação:

```bash
python chatbot/main.py
```

Observação: dependendo do framework usado em `chatbot/main.py`, o comando de execução pode variar (uvicorn, flask, etc.). Ajuste conforme necessário.

## Testes

Execute a suíte de testes com `pytest`:

```bash
pytest -q
```

## Desenvolvimento

- Lint/format: adicione ferramentas como `black`, `ruff` ou `flake8` conforme preferir.
- Ao alterar integração com LLMs, mantenha segredos fora do repositório e use variáveis de ambiente.

## Contribuindo

1. Fork e branch por feature/bugfix
2. Abra um Pull Request descrevendo a mudança

## Licença

Licença não especificada — adicione um arquivo `LICENSE` se desejar tornar o repositório público com licença explícita.

---

Se quiser, eu posso:

- Ajustar o README com detalhes reais das variáveis de ambiente lendo os arquivos de configuração
- Gerar um `.env.example` com chaves esperadas
- Atualizar o `pyproject.toml` com instruções de instalação mais explícitas

Diga qual opção prefere.

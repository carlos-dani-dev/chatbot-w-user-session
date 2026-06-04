# Chatbot API com LangChain + Gemini

Uma API FastAPI multiusuário para chatbot com gerenciamento de sessões, histórico de mensagens e integração com Google Gemini via LangChain.

## Requisitos

- Python >= 3.13
- Poetry (gerenciador de pacotes)
- Credenciais do Gemini (API KEY)

## Setup e Instalação

### 1. Instalar dependências com Poetry

```bash
cd /caminho/para/chatbot
poetry install
```
### 2. Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto ou export as variáveis:

` cp .env.example .env `
## Executar a API

```bash
# Ativar ambiente Poetry
poetry shell

# Rodar
task run
```

A API estará disponível em `http://localhost:8000`

### Documentação interativa

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Estrutura do Banco de Dados

### Tabela `users`
- `id` (int, PK)
- `email` (string, UNIQUE)
- `username` (string)
- `hashed_password` (string)
- `created_at` (datetime)

### Tabela `sessions`
- `id` (int, PK)
- `user_id` (int, FK -> users.id)
- `title` (string)
- `created_at` (datetime)
- `updated_at` (datetime)

### Tabela `messages`
- `id` (int, PK)
- `name` (string)
- `role` (string, "user" | "assistant")
- `content` (string)
- `created_at` (datetime)
- `updated_at` (datetime)
- `session_id` (int, FK -> sessions.id)

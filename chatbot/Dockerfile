# Stage 1: Builder
FROM python:3.13-slim as builder

# Definir variáveis de ambiente
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    POETRY_VIRTUALENVS_IN_PROJECT=true \
    POETRY_VIRTUALENVS_PATH=/app/.venv

# Instalar Poetry
RUN pip install poetry

# Definir diretório de trabalho
WORKDIR /app

# Copiar arquivo de dependências do Poetry
COPY pyproject.toml poetry.lock* ./

# Instalar dependências
RUN poetry install --no-root

# Stage 2: Runtime
FROM python:3.13-slim

# Definir variáveis de ambiente
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/app/.venv/bin:$PATH"

# Instalar dependências do sistema (se necessário)
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Criar usuário não-root para segurança
RUN useradd -m -u 1000 appuser

# Definir diretório de trabalho
WORKDIR /app

# Copiar ambiente virtual do stage anterior
COPY --from=builder --chown=appuser:appuser /app/.venv /app/.venv

# Copiar código da aplicação
COPY --chown=appuser:appuser . .

# Trocar para usuário não-root
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/docs || exit 1

# Expor porta
EXPOSE 8000

# Comando padrão
CMD ["task", "run"]

.PHONY: help build up down logs shell test clean health

# Variáveis
DOCKER_COMPOSE := docker-compose
DOCKER := docker
PYTHON := python3

# Cores para output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[1;33m
RED := \033[0;31m
NC := \033[0m # No Color

help: ## Mostrar esta mensagem de help
	@echo "$(BLUE)╔════════════════════════════════════════╗$(NC)"
	@echo "$(BLUE)║  Chatbot API - Makefile Commands       ║$(NC)"
	@echo "$(BLUE)╚════════════════════════════════════════╝$(NC)"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(GREEN)%-20s$(NC) %s\n", $$1, $$2}'
	@echo ""

# ============= BUILD =============

build: ## Build da imagem Docker (desenvolvimento)
	@echo "$(BLUE)Building Docker image...$(NC)"
	$(DOCKER_COMPOSE) build chatbot-api
	@echo "$(GREEN)✓ Build completed!$(NC)"

build-prod: ## Build da imagem Docker (produção - distroless)
	@echo "$(BLUE)Building production Docker image...$(NC)"
	$(DOCKER) build -f Dockerfile.prod -t chatbot-api:prod .
	@echo "$(GREEN)✓ Production build completed!$(NC)"

rebuild: clean build ## Remover e reconstruir imagem

# ============= EXECUÇÃO =============

up: ## Iniciar containers
	@echo "$(BLUE)Starting containers...$(NC)"
	@if [ ! -f ".env" ]; then \
		echo "$(YELLOW)⚠ .env not found! Creating from .env.example...$(NC)"; \
		cp .env.example .env || cp .env.docker.example .env; \
		echo "$(YELLOW)⚠ Please configure .env with your GOOGLE_API_KEY$(NC)"; \
	fi
	$(DOCKER_COMPOSE) up -d
	@sleep 2
	@echo "$(GREEN)✓ Containers started!$(NC)"
	@$(MAKE) health

down: ## Parar containers
	@echo "$(BLUE)Stopping containers...$(NC)"
	$(DOCKER_COMPOSE) down
	@echo "$(GREEN)✓ Containers stopped!$(NC)"

restart: ## Reiniciar containers
	@echo "$(BLUE)Restarting containers...$(NC)"
	$(DOCKER_COMPOSE) restart
	@echo "$(GREEN)✓ Containers restarted!$(NC)"

logs: ## Ver logs em tempo real
	@echo "$(BLUE)Showing logs (Ctrl+C to exit)...$(NC)"
	$(DOCKER_COMPOSE) logs -f chatbot-api

logs-all: ## Ver logs de todos os serviços
	@echo "$(BLUE)Showing all logs (Ctrl+C to exit)...$(NC)"
	$(DOCKER_COMPOSE) logs -f

# ============= DESENVOLVIMENTO =============

shell: ## Acessar shell do container
	@echo "$(BLUE)Entering container shell...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api bash

python-shell: ## Acessar Python shell do container
	@echo "$(BLUE)Entering Python shell...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api python

cmd: ## Executar comando no container (uso: make cmd CMD="seu comando")
	@$(DOCKER_COMPOSE) exec chatbot-api $(CMD)

install: ## Instalar nova dependência (uso: make install PKG="nome-pacote")
	@$(DOCKER_COMPOSE) exec chatbot-api poetry add $(PKG)

install-dev: ## Instalar dependência de desenvolvimento (uso: make install-dev PKG="nome-pacote")
	@$(DOCKER_COMPOSE) exec chatbot-api poetry add --group dev $(PKG)

test: ## Rodar testes
	@echo "$(BLUE)Running tests...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api pytest tests/ -v

test-cov: ## Rodar testes com cobertura
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api pytest tests/ --cov=chatbot --cov-report=html

lint: ## Rodar linter
	@echo "$(BLUE)Running linter...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api flake8 chatbot/

format: ## Formatar código
	@echo "$(BLUE)Formatting code...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api black chatbot/ tests/
	$(DOCKER_COMPOSE) exec chatbot-api isort chatbot/ tests/
	@echo "$(GREEN)✓ Code formatted!$(NC)"

mypy: ## Verificar tipos com mypy
	@echo "$(BLUE)Checking types...$(NC)"
	$(DOCKER_COMPOSE) exec chatbot-api mypy chatbot/

# ============= MANUTENÇÃO =============

ps: ## Listar containers em execução
	@echo "$(BLUE)Container status:$(NC)"
	@$(DOCKER_COMPOSE) ps

health: ## Verificar saúde da aplicação
	@echo "$(BLUE)Checking application health...$(NC)"
	@if $(DOCKER_COMPOSE) exec chatbot-api curl -f http://localhost:8000/docs > /dev/null 2>&1; then \
		echo "$(GREEN)✓ API is healthy!$(NC)"; \
		echo ""; \
		echo "$(BLUE)Available endpoints:$(NC)"; \
		echo "  Swagger UI:     http://localhost:8000/docs"; \
		echo "  ReDoc:          http://localhost:8000/redoc"; \
		echo "  OpenAPI JSON:   http://localhost:8000/openapi.json"; \
	else \
		echo "$(RED)✗ API is not responding!$(NC)"; \
		exit 1; \
	fi

clean: ## Remover containers e redes (dados persistem)
	@echo "$(YELLOW)⚠ Removing containers and networks...$(NC)"
	$(DOCKER_COMPOSE) down
	@echo "$(GREEN)✓ Cleaned!$(NC)"

clean-all: ## Remover TUDO (containers, networks, volumes, dados)
	@echo "$(RED)⚠⚠ WARNING: This will remove all data!$(NC)"
	@read -p "Type 'yes' to confirm: " confirm; \
	if [ "$$confirm" = "yes" ]; then \
		$(DOCKER_COMPOSE) down -v; \
		echo "$(GREEN)✓ Everything cleaned!$(NC)"; \
	else \
		echo "$(YELLOW)Cancelled!$(NC)"; \
	fi

prune: ## Remover imagens e containers não utilizados
	@echo "$(BLUE)Pruning Docker system...$(NC)"
	$(DOCKER) system prune -f
	@echo "$(GREEN)✓ Pruned!$(NC)"

env-check: ## Verificar variáveis de ambiente
	@echo "$(BLUE)Checking environment variables...$(NC)"
	@if [ -f ".env" ]; then \
		echo "$(GREEN)✓ .env file found$(NC)"; \
		echo ""; \
		echo "$(YELLOW)Variables loaded:$(NC)"; \
		grep -v "^#" .env | grep "=" || echo "No variables found"; \
	else \
		echo "$(RED)✗ .env file not found!$(NC)"; \
		exit 1; \
	fi

images: ## Listar imagens Docker
	@echo "$(BLUE)Docker images:$(NC)"
	@$(DOCKER) images | grep -E "chatbot|REPOSITORY"

# ============= DESENVOLVIMENTO AVANÇADO =============

dev: ## Iniciar com PostgreSQL e Redis (docker-compose.dev.yml)
	@echo "$(BLUE)Starting development environment...$(NC)"
	$(DOCKER_COMPOSE) -f docker-compose.dev.yml up -d
	@sleep 2
	@echo "$(GREEN)✓ Development environment started!$(NC)"
	@echo ""
	@echo "$(BLUE)Available services:$(NC)"
	@echo "  API:     http://localhost:8000"
	@echo "  PgAdmin: http://localhost:5050"
	@echo "  Redis:   localhost:6379"

dev-down: ## Parar desenvolvimento avançado
	@echo "$(BLUE)Stopping development environment...$(NC)"
	$(DOCKER_COMPOSE) -f docker-compose.dev.yml down
	@echo "$(GREEN)✓ Development environment stopped!$(NC)"

dev-logs: ## Logs do desenvolvimento avançado
	@echo "$(BLUE)Showing development logs (Ctrl+C to exit)...$(NC)"
	$(DOCKER_COMPOSE) -f docker-compose.dev.yml logs -f

# ============= INFO =============

info: ## Mostrar informações do projeto
	@echo "$(BLUE)╔════════════════════════════════════════╗$(NC)"
	@echo "$(BLUE)║  Chatbot API - Project Information    ║$(NC)"
	@echo "$(BLUE)╚════════════════════════════════════════╝$(NC)"
	@echo ""
	@echo "$(GREEN)Project Structure:$(NC)"
	@echo "  Root: /home/nil/Code/Chatbot-langchain-tp-apli"
	@echo "  API Code: ./chatbot"
	@echo "  Tests: ./tests"
	@echo ""
	@echo "$(GREEN)Docker Setup:$(NC)"
	@echo "  Build file: Dockerfile"
	@echo "  Build file (prod): Dockerfile.prod"
	@echo "  Compose file: docker-compose.yml"
	@echo "  Compose file (dev): docker-compose.dev.yml"
	@echo ""
	@echo "$(GREEN)Configuration:$(NC)"
	@echo "  Environment: .env (copy from .env.example)"
	@echo "  Package manager: Poetry"
	@echo "  Python version: 3.11"
	@echo ""
	@echo "$(GREEN)API Server:$(NC)"
	@echo "  Framework: FastAPI"
	@echo "  Port: 8000"
	@echo "  Reload: enabled (development)"

# ============= WORKFLOWS =============

start: build up ## Build e iniciar (atalho)

stop: down ## Parar containers (atalho)

reset: clean-all build up ## Limpar tudo e recomeçar

ci: build test lint ## Executar pipeline de CI

.DEFAULT_GOAL := help

#!/bin/bash

# Script helper para Docker - Chatbot API
# Uso: ./docker-helper.sh [comando]

set -e

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Funções auxiliares
print_header() {
    echo -e "${BLUE}═══════════════════════════════════════${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}═══════════════════════════════════════${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# Comandos disponíveis
help() {
    print_header "Chatbot Docker Helper"
    echo ""
    echo "Comandos disponíveis:"
    echo ""
    echo -e "${GREEN}Build${NC}"
    echo "  ./docker-helper.sh build              - Build da imagem Docker"
    echo "  ./docker-helper.sh build:prod         - Build otimizado para produção"
    echo ""
    echo -e "${GREEN}Execução${NC}"
    echo "  ./docker-helper.sh up                 - Iniciar containers"
    echo "  ./docker-helper.sh down               - Parar containers"
    echo "  ./docker-helper.sh restart            - Reiniciar containers"
    echo "  ./docker-helper.sh logs               - Ver logs em tempo real"
    echo ""
    echo -e "${GREEN}Desenvolvimento${NC}"
    echo "  ./docker-helper.sh shell              - Acessar shell do container"
    echo "  ./docker-helper.sh test               - Rodar testes"
    echo "  ./docker-helper.sh lint               - Rodar linter"
    echo ""
    echo -e "${GREEN}Manutenção${NC}"
    echo "  ./docker-helper.sh clean              - Remover containers e redes"
    echo "  ./docker-helper.sh clean:all          - Remover tudo (incluindo volumes)"
    echo "  ./docker-helper.sh health             - Verificar saúde da aplicação"
    echo "  ./docker-helper.sh ps                 - Listar containers"
    echo ""
    echo -e "${GREEN}Utilidades${NC}"
    echo "  ./docker-helper.sh env-check          - Verificar variáveis de ambiente"
    echo "  ./docker-helper.sh info               - Informações da imagem"
    echo "  ./docker-helper.sh help               - Mostrar esta mensagem"
    echo ""
}

build() {
    print_header "Building Docker Image (Development)"
    docker-compose build chatbot-api
    print_success "Imagem built com sucesso!"
}

build_prod() {
    print_header "Building Docker Image (Production)"
    docker build -f Dockerfile.prod -t chatbot-api:prod .
    print_success "Imagem de produção built com sucesso!"
}

up() {
    print_header "Starting Containers"
    if [ ! -f ".env" ]; then
        print_warning "Arquivo .env não encontrado!"
        print_warning "Copiando de .env.example..."
        if [ -f ".env.example" ]; then
            cp .env.example .env
            print_warning "Configure o arquivo .env com suas variáveis!"
        else
            print_error "Arquivo .env.example não encontrado!"
            return 1
        fi
    fi
    
    docker-compose up -d
    print_success "Containers iniciados!"
    sleep 2
    health
}

down() {
    print_header "Stopping Containers"
    docker-compose down
    print_success "Containers parados!"
}

restart() {
    print_header "Restarting Containers"
    docker-compose restart
    print_success "Containers reiniciados!"
}

logs() {
    print_header "Logs (Press Ctrl+C to exit)"
    docker-compose logs -f chatbot-api
}

shell() {
    print_header "Acessando Shell do Container"
    docker-compose exec chatbot-api bash
}

test() {
    print_header "Running Tests"
    docker-compose exec chatbot-api pytest tests/ -v
}

lint() {
    print_header "Running Linter"
    docker-compose exec chatbot-api flake8 chatbot/
}

clean() {
    print_header "Cleaning Containers and Networks"
    docker-compose down
    print_success "Containers e redes removidos!"
}

clean_all() {
    print_header "Cleaning Everything (Containers, Networks, Volumes)"
    docker-compose down -v
    print_warning "TUDO foi removido, incluindo volumes de dados!"
}

health() {
    print_header "Health Check"
    
    # Verificar se o container está rodando
    if ! docker-compose ps chatbot-api | grep -q "Up"; then
        print_error "Container não está rodando!"
        return 1
    fi
    
    print_success "Container está rodando"
    
    # Testar endpoint
    if docker-compose exec chatbot-api curl -f http://localhost:8000/docs > /dev/null 2>&1; then
        print_success "API está saudável!"
        
        # Mostrar URL da documentação
        echo ""
        echo -e "${BLUE}Documentação Swagger:${NC} http://localhost:8000/docs"
        echo -e "${BLUE}ReDoc:${NC} http://localhost:8000/redoc"
        echo -e "${BLUE}OpenAPI JSON:${NC} http://localhost:8000/openapi.json"
    else
        print_error "API não está respondendo!"
        return 1
    fi
}

ps() {
    print_header "Docker Compose Status"
    docker-compose ps
}

env_check() {
    print_header "Environment Variables Check"
    
    if [ ! -f ".env" ]; then
        print_error "Arquivo .env não encontrado!"
        return 1
    fi
    
    echo ""
    print_warning "Variáveis carregadas do .env:"
    echo ""
    
    while IFS='=' read -r key value; do
        if [[ ! "$key" =~ ^#.* ]] && [ -n "$key" ]; then
            if [ -z "$value" ]; then
                print_error "$key = (vazio!)"
            else
                echo -e "${GREEN}✓${NC} $key = ***"
            fi
        fi
    done < .env
    
    echo ""
    echo "Verificando variáveis no container..."
    docker-compose exec chatbot-api printenv | grep -E "GOOGLE_API_KEY|GEMINI_MODEL|PYTHONUNBUFFERED" || print_warning "Variáveis não encontradas no container"
}

info() {
    print_header "Docker Image Information"
    echo ""
    echo "Development Image:"
    docker images chatbot-api:latest || echo "Não encontrada"
    echo ""
    echo "Production Image:"
    docker images chatbot-api:prod || echo "Não encontrada"
}

# Main
if [ $# -eq 0 ]; then
    help
    exit 0
fi

case "$1" in
    build)
        build
        ;;
    build:prod)
        build_prod
        ;;
    up)
        up
        ;;
    down)
        down
        ;;
    restart)
        restart
        ;;
    logs)
        logs
        ;;
    shell)
        shell
        ;;
    test)
        test
        ;;
    lint)
        lint
        ;;
    clean)
        clean
        ;;
    clean:all)
        clean_all
        ;;
    health)
        health
        ;;
    ps)
        ps
        ;;
    env-check)
        env_check
        ;;
    info)
        info
        ;;
    help|--help|-h)
        help
        ;;
    *)
        print_error "Comando desconhecido: $1"
        help
        exit 1
        ;;
esac

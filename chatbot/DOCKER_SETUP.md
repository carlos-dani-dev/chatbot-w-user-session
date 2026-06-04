# Docker Setup - Chatbot API

## 📋 Pré-requisitos

- Docker instalado (versão 20.10+)
- Docker Compose instalado (versão 1.29+)
- Arquivo `.env` na raiz do projeto com as variáveis necessárias

## 🚀 Quick Start

### Opção 1: Usando Docker Compose (Recomendado)

```bash
# Build da imagem
docker-compose build

# Iniciar a aplicação
docker-compose up -d

# Verificar logs
docker-compose logs -f chatbot-api

# Parar a aplicação
docker-compose down
```

### Opção 2: Usando Docker Diretamente

```bash
# Build da imagem
docker build -t chatbot-api:latest .

# Executar container
docker run -d \
  --name chatbot-api \
  -p 8000:8000 \
  --env-file .env \
  chatbot-api:latest

# Verificar logs
docker logs -f chatbot-api

# Parar container
docker stop chatbot-api
docker rm chatbot-api
```

## 📝 Configuração do .env

Certifique-se de que o arquivo `.env` contém:

```env
GOOGLE_API_KEY=sua_chave_api_aqui
GEMINI_MODEL=gemini-1.5-pro
```

**⚠️ Nota**: Nunca commite o `.env` no Git! Ele está no `.gitignore`.

## 🔍 Verificando a Saúde da Aplicação

```bash
# Health check manual
curl http://localhost:8000/docs

# Endpoint raiz
curl http://localhost:8000/

# Com docker-compose
docker-compose exec chatbot-api curl http://localhost:8000/
```

## 📊 Estrutura do Dockerfile

### Stage 1: Builder
- Instala Poetry
- Cria ambiente virtual
- Instala dependências

### Stage 2: Runtime
- Imagem slim final (menor tamanho)
- Copia apenas o necessário
- Usuário não-root por segurança
- Health check automático

## 🎯 Recursos do Docker Setup

✅ **Multi-stage build**: Reduz tamanho da imagem final
✅ **Usuário não-root**: Melhor segurança
✅ **Health check**: Monitora saúde da aplicação
✅ **Otimização de cache**: Camadas bem estruturadas
✅ **Environment variables**: Fácil configuração
✅ **Volume para desenvolvimento**: Hot reload (remover em produção)

## 📦 Tamanho da Imagem

Esperado: ~500-600 MB (com dependencies)

Para verificar:
```bash
docker images chatbot-api
```

## 🔧 Variáveis de Ambiente

### Obrigatórias
- `GOOGLE_API_KEY`: Chave da API Google Gemini

### Opcionais
- `GEMINI_MODEL`: Nome do modelo (padrão: `gemini-1.5-pro`)
- `PYTHONUNBUFFERED`: Desabilita buffering (padrão: 1)

## 🚢 Produção

Para ambiente de produção, considere:

### 1. Remover volume de desenvolvimento

```yaml
# Remova a seção volumes do docker-compose.yml
# volumes:
#   - ./chatbot:/app/chatbot
```

### 2. Usar reverse proxy (Nginx)

```bash
# Adicionar nginx ao docker-compose.yml
# e configurar upstream para a API
```

### 3. Usar variáveis seguras

```bash
# Usar secrets do Docker ou gerenciador de secrets
# docker secret create google_api_key ./secrets/api_key
```

### 4. Limitar recursos

```yaml
deploy:
  resources:
    limits:
      cpus: '1'
      memory: 1G
    reservations:
      cpus: '0.5'
      memory: 512M
```

### 5. Configurar restart policy

```yaml
restart: always  # Em produção
# ou
restart: unless-stopped
```

## 🐛 Troubleshooting

### Container não inicia

```bash
# Ver logs detalhados
docker-compose logs chatbot-api

# Entrar no container
docker-compose exec chatbot-api bash
```

### Erro: "GOOGLE_API_KEY não configurado"

```bash
# Verificar se .env está carregado
docker-compose exec chatbot-api printenv | grep GOOGLE_API_KEY

# Recarregar variáveis
docker-compose down
docker-compose up -d
```

### Porta 8000 já está em uso

```bash
# Mudar porta no docker-compose.yml
ports:
  - "8001:8000"  # Mapeia 8001 do host para 8000 do container

# Ou liberar a porta
lsof -i :8000
kill -9 <PID>
```

### Build falha

```bash
# Limpar cache de build
docker-compose build --no-cache

# Ou remover imagem antiga
docker rmi chatbot-api
docker-compose build
```

## 📚 Comandos Úteis

```bash
# Listar containers em execução
docker-compose ps

# Ver logs em tempo real
docker-compose logs -f

# Executar comando no container
docker-compose exec chatbot-api ls -la

# Acessar shell do container
docker-compose exec chatbot-api bash

# Remover tudo (containers, networks, volumes)
docker-compose down -v

# Rebuild específico
docker-compose up --build
```

## 🔐 Segurança

- ✅ Usuário não-root (appuser:1000)
- ✅ Sem cache de pip
- ✅ Sem dependências desnecessárias
- ✅ Health check implementado
- ✅ `.env` protegido no `.gitignore`

## 📖 Referências

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Python Docker Best Practices](https://docs.docker.com/language/python/build-images/)
- [Poetry Documentation](https://python-poetry.org/docs/)

## 🆘 Suporte

Se encontrar problemas, verifique:

1. Docker e Docker Compose instalados: `docker --version && docker-compose --version`
2. Arquivo `.env` existe e contém as variáveis corretas
3. Porta 8000 está disponível
4. Conexão com internet (para baixar imagens e dependências)
5. Espaço em disco suficiente

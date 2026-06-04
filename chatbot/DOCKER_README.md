# 🐳 Docker - Chatbot API

Guia completo para executar a aplicação Chatbot API usando Docker e Docker Compose com Poetry.

## 📦 Arquivos Criados

### 1. **Dockerfile** (Principal)
- Build multi-stage para otimizar tamanho
- Python 3.11 slim
- Usuário não-root para segurança
- Health check integrado
- Porta: 8000

### 2. **Dockerfile.prod** (Produção)
- Versão ultra-slim usando distroless
- Ainda mais leve e seguro
- Recomendado para produção

### 3. **docker-compose.yml** (Padrão)
- Configuração simplificada
- Ideal para desenvolvimento e testes
- Volume para hot reload

### 4. **docker-compose.dev.yml** (Desenvolvimento Avançado)
- Inclui PostgreSQL + PgAdmin
- Redis para caching
- Hot reload habilitado
- Serviços opcionais

### 5. **docker-helper.sh** (Script Helper)
- Simplifica comandos Docker
- 15+ comandos úteis
- Cores e mensagens informativas

### 6. **.dockerignore**
- Otimiza camadas da imagem
- Exclui arquivos desnecessários

### 7. **Documentação**
- `DOCKER_SETUP.md`: Guia detalhado
- `.env.docker.example`: Template de variáveis

## 🚀 Quick Start

### Opção 1: Com Script Helper (Recomendado)

```bash
# Build
./docker-helper.sh build

# Iniciar
./docker-helper.sh up

# Ver status
./docker-helper.sh ps

# Verificar saúde
./docker-helper.sh health

# Logs
./docker-helper.sh logs

# Parar
./docker-helper.sh down
```

### Opção 2: Com Docker Compose Direto

```bash
# Build
docker-compose build

# Iniciar
docker-compose up -d

# Status
docker-compose ps

# Logs
docker-compose logs -f

# Parar
docker-compose down
```

### Opção 3: Desenvolvimento Avançado

```bash
# Com PostgreSQL, PgAdmin e Redis
docker-compose -f docker-compose.dev.yml up -d

# Hot reload automático
# API: http://localhost:8000
# PgAdmin: http://localhost:5050
# Redis: localhost:6379
```

## 📋 Comandos do docker-helper.sh

```
Build:
  ./docker-helper.sh build              # Build desenvolvimento
  ./docker-helper.sh build:prod         # Build produção

Execução:
  ./docker-helper.sh up                 # Iniciar
  ./docker-helper.sh down               # Parar
  ./docker-helper.sh restart            # Reiniciar
  ./docker-helper.sh logs               # Logs em tempo real

Desenvolvimento:
  ./docker-helper.sh shell              # Acessar shell
  ./docker-helper.sh test               # Rodar testes
  ./docker-helper.sh lint               # Linter

Manutenção:
  ./docker-helper.sh clean              # Remover containers
  ./docker-helper.sh clean:all          # Remover tudo
  ./docker-helper.sh health             # Health check
  ./docker-helper.sh ps                 # Listar containers

Utilidades:
  ./docker-helper.sh env-check          # Verificar .env
  ./docker-helper.sh info               # Info de imagens
  ./docker-helper.sh help               # Mostrar help
```

## 🔐 Configuração de Variáveis

1. Copie o template:
```bash
cp .env.example .env
# ou
cp .env.docker.example .env
```

2. Configure as variáveis:
```env
GOOGLE_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-1.5-pro
```

3. Nunca commite `.env` no Git!

## 🌐 Acessando a API

Depois de iniciar:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json
- **API Raiz**: http://localhost:8000/

## 📊 Estrutura Multi-Stage

```
Dockerfile
├── Stage 1: Builder
│   ├── Python 3.11 slim
│   ├── Instala Poetry
│   └── Cria venv com dependências
│
└── Stage 2: Runtime
    ├── Python 3.11 slim
    ├── Copia venv do builder
    ├── Usuário não-root
    ├── Health check
    └── Roda aplicação
```

**Resultado**: Imagem ~500-600 MB (compacta!)

## 🐳 Imagens Usadas

| Imagem | Uso | Tamanho |
|--------|-----|---------|
| python:3.11-slim | Build e Runtime | ~150 MB |
| postgres:15-alpine | DB (opcional) | ~70 MB |
| redis:7-alpine | Cache (opcional) | ~30 MB |
| dpage/pgadmin4 | UI DB (opcional) | ~250 MB |

## 🔧 Produção - Checklist

- [ ] Usar `Dockerfile.prod` (distroless)
- [ ] Remover volumes de desenvolvimento
- [ ] Configurar secrets para chaves
- [ ] Usar reverse proxy (Nginx)
- [ ] Limitar recursos (CPU/Memory)
- [ ] Configurar logs centralizados
- [ ] Usar health checks
- [ ] Habilitar auto-restart

## 🆘 Troubleshooting

### Container não inicia
```bash
docker-compose logs chatbot-api
./docker-helper.sh shell
```

### Porta 8000 ocupada
```bash
# docker-compose.yml
ports:
  - "8001:8000"
```

### GOOGLE_API_KEY não configurado
```bash
./docker-helper.sh env-check
cat .env  # Verificar se existe
```

### Erro de permissão
```bash
chmod +x docker-helper.sh
```

## 📚 Arquivos de Referência

- `DOCKER_SETUP.md` - Documentação completa
- `docker-compose.yml` - Configuração padrão
- `docker-compose.dev.yml` - Com serviços extras
- `Dockerfile` - Build desenvolvimento
- `Dockerfile.prod` - Build produção
- `.dockerignore` - Otimizações de build

## 🚀 Próximos Passos

1. **Ci/CD**: Adicionar GitHub Actions
2. **Orchestration**: Kubernetes (kubectl)
3. **Monitoring**: Prometheus + Grafana
4. **Logging**: ELK Stack ou Loki
5. **Registry**: Push para Docker Hub/ECR

## ✅ Checklist de Setup

- [ ] Docker e Docker Compose instalados
- [ ] Arquivo `.env` criado com GOOGLE_API_KEY
- [ ] Dockerfile, docker-compose.yml criados
- [ ] docker-helper.sh com permissão de execução
- [ ] `./docker-helper.sh build` executado com sucesso
- [ ] `./docker-helper.sh up` iniciou sem erros
- [ ] `./docker-helper.sh health` retornou verde
- [ ] Acessou http://localhost:8000/docs

Pronto! 🎉 Sua aplicação está containerizada!

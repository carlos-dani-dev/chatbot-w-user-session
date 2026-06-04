# 🐳 DOCKER SETUP FINALIZADO

## ✅ O Que Foi Criado

### 📦 Arquivos Docker (4)
1. **Dockerfile** - Build multi-stage para desenvolvimento
2. **Dockerfile.prod** - Build distroless ultra-otimizado para produção
3. **docker-compose.yml** - Orquestração padrão (desenvolvimento)
4. **docker-compose.dev.yml** - Com PostgreSQL, PgAdmin e Redis

### 🔧 Configuração (3)
1. **.dockerignore** - Otimiza camadas do build
2. **.env.docker.example** - Template de variáveis de ambiente
3. **pyproject.toml** - Já presente (Poetry)

### 🛠️ Automação (2)
1. **docker-helper.sh** - Script bash com 15+ comandos
2. **Makefile** - Alternativa com make (20+ targets)

### 📚 Documentação (2)
1. **DOCKER_SETUP.md** - Guia completo e detalhado
2. Este arquivo

---

## 🚀 Como Começar (3 passos)

### 1️⃣ Preparar Ambiente
```bash
cp .env.example .env
# Edite .env e adicione: GOOGLE_API_KEY=sua_chave_aqui
```

### 2️⃣ Build da Imagem
```bash
# Opção A: Script Helper (Recomendado)
chmod +x docker-helper.sh
./docker-helper.sh build

# Opção B: Makefile
make build

# Opção C: Docker Compose
docker-compose build chatbot-api
```

### 3️⃣ Iniciar a Aplicação
```bash
# Opção A: Script Helper
./docker-helper.sh up
./docker-helper.sh health

# Opção B: Makefile
make up
make health

# Opção C: Docker Compose
docker-compose up -d
curl http://localhost:8000/
```

---

## 📋 Comandos Principais

### Via script-helper.sh
```bash
./docker-helper.sh build          # Build imagem
./docker-helper.sh up             # Iniciar
./docker-helper.sh down           # Parar
./docker-helper.sh logs           # Logs em tempo real
./docker-helper.sh shell          # Acessar shell
./docker-helper.sh health         # Verificar saúde
./docker-helper.sh test           # Rodar testes
./docker-helper.sh clean          # Remover tudo
./docker-helper.sh help           # Ver ajuda
```

### Via Makefile
```bash
make build                # Build imagem
make up                   # Iniciar
make down                 # Parar
make logs                 # Logs
make shell                # Shell
make test                 # Testes
make format               # Formatar código
make health               # Saúde
make clean                # Limpar
make help                 # Ver ajuda
```

### Via Docker Compose direto
```bash
docker-compose build
docker-compose up -d
docker-compose logs -f
docker-compose down
```

---

## 🌐 Acessar a API

Após iniciar com `./docker-helper.sh up` ou `make up`:

| Recurso | URL |
|---------|-----|
| **Swagger UI** | http://localhost:8000/docs |
| **ReDoc** | http://localhost:8000/redoc |
| **OpenAPI** | http://localhost:8000/openapi.json |
| **Raiz** | http://localhost:8000/ |

---

## 📊 Estrutura das Imagens Docker

### Desenvolvimento (Dockerfile)
```
python:3.11-slim (150 MB)
    ↓
+ Poetry + Dependências
    ↓
+ Usuário não-root
    ↓
+ Health check
    ↓
Imagem Final: ~500-600 MB
```

### Produção (Dockerfile.prod)
```
distroless/python3.11 (très slim)
    ↓
+ Dependências apenas
    ↓
+ Sem shell, sem apt
    ↓
Imagem Final: ~200-300 MB (!)
```

---

## 🔧 Variáveis de Ambiente

Arquivo: `.env` (crie a partir de `.env.example`)

```env
GOOGLE_API_KEY=sua_chave_aqui          # OBRIGATÓRIO
GEMINI_MODEL=gemini-1.5-pro            # Opcional
PYTHONUNBUFFERED=1                     # Automático
```

**⚠️ IMPORTANTE**: Nunca commite `.env` no Git!

---

## 💾 Volumes & Networks

### Volumes (Desenvolvimento)
- `./chatbot:/app/chatbot` → Hot reload código Python
- `./tests:/app/tests` → Acesso aos testes
- **Remover em produção!**

### Networks
- `chatbot-network` → Comunicação entre serviços

---

## 🎯 Casos de Uso

### Desenvolvimento Local
```bash
./docker-helper.sh up
./docker-helper.sh logs
./docker-helper.sh shell  # Para debugging
```

### Testes Automated
```bash
./docker-helper.sh test
./docker-helper.sh lint
```

### Produção
```bash
./docker-helper.sh build:prod
docker run -p 8000:8000 --env-file .env chatbot-api:prod
```

### Desenvolvimento com Database
```bash
docker-compose -f docker-compose.dev.yml up -d
# PostgreSQL: localhost:5432
# PgAdmin: http://localhost:5050
# Redis: localhost:6379
```

---

## 🔐 Segurança

✅ **Usuário não-root** (appuser:1000)
✅ **Sem privilégios elevados**
✅ **`.env` protegido** (em `.gitignore`)
✅ **Multi-stage** (reduz surface de ataque)
✅ **Health checks** (monitora saúde)
✅ **Sem cache de pip** (dependências limpas)

---

## 📈 Performance

| Métrica | Valor |
|---------|-------|
| Tamanho (dev) | ~500-600 MB |
| Tamanho (prod) | ~200-300 MB |
| Startup time | <5s |
| Health check | A cada 30s |

---

## 🆘 Troubleshooting

### Container não inicia
```bash
./docker-helper.sh logs
docker-compose logs chatbot-api
```

### GOOGLE_API_KEY não funciona
```bash
./docker-helper.sh env-check
cat .env  # Verificar se existe e tem valor
```

### Porta 8000 ocupada
Editar `docker-compose.yml`:
```yaml
ports:
  - "8001:8000"  # Usar porta 8001 em vez de 8000
```

### Reconstruir tudo do zero
```bash
./docker-helper.sh clean
./docker-helper.sh build
./docker-helper.sh up
```

---

## 📚 Documentação Relacionada

- **DOCKER_SETUP.md** → Guia técnico detalhado (100+ linhas)
- **docker-helper.sh** → `./docker-helper.sh help`
- **Makefile** → `make help`
- Comentários nos arquivos Docker

---

## ✅ Verificação Final

Para validar o setup:

```bash
# Opção 1: Automático
bash verify-docker-setup.sh

# Opção 2: Manual
docker --version
docker-compose --version
ls -la Dockerfile docker-compose.yml
./docker-helper.sh build
./docker-helper.sh up
./docker-helper.sh health
```

---

## 🎓 Próximos Passos

1. **Setup**: `chmod +x docker-helper.sh`
2. **Build**: `./docker-helper.sh build`
3. **Run**: `./docker-helper.sh up`
4. **Test**: `./docker-helper.sh health`
5. **Develop**: `./docker-helper.sh logs`

---

## 🎉 Pronto!

Sua aplicação **Chatbot API com LangChain + Gemini** está completamente containerizada!

### Para começar agora:
```bash
chmod +x docker-helper.sh
./docker-helper.sh build
./docker-helper.sh up
# Acesse: http://localhost:8000/docs
```

---

**Dúvidas?** Veja a documentação em `DOCKER_SETUP.md` ou execute `./docker-helper.sh help`

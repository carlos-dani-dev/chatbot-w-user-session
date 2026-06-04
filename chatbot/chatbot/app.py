from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .models import Base
from .database import engine
from .routes import auth, session, message

# Criar tabelas no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Chatbot API com LangChain + Gemini",
    description="API para chatbot multiusuário com gerenciamento de sessões usando Gemini via LangChain",
    version="1.0.0",
)

# Incluir os routers
app.include_router(auth.router)
app.include_router(session.router)
app.include_router(message.router)

app.add_middleware(
    CORSMiddleware,
    # Permite todas as origens para desenvolvimento. SUBSTITUIR POR UMA URL SEGURA em produção!
    allow_origins=["*"], 
    
    allow_credentials=True,
    
    # CRÍTICO: Deve permitir todos os métodos para que OPTIONS funcione
    allow_methods=["*"], 
    
    # CRÍTICO: Deve permitir todos os headers para que Content-Type e Authorization funcionem
    allow_headers=["*"], 
)

app.mount("/web", StaticFiles(directory="web", html=True), name="static")

# ========== ENDPOINT RAIZ ==========

from starlette.responses import RedirectResponse

@app.get('/')
def read_root():
    """return {
        'message': 'Olá Mundo! API de Chatbot com Gemini (LangChain)',
        'docs': '/docs',
        'endpoints': {
            'auth': '/auth/register, /auth/login',
            'sessions': '/sessions, /sessions/{session_id}',
            'messages': '/sessions/{session_id}/messages',
        }
    }"""
    return RedirectResponse(url="/web/auth.html")

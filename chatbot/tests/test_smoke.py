"""
Testes de smoke para validar que os módulos carregam sem erros.
Executa: python -m pytest tests/test_smoke.py -v
Ou: poetry run pytest tests/test_smoke.py -v
"""

import sys
from pathlib import Path

# Adiciona o diretório pai ao path para imports locais
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_imports():
    """Testa se os módulos principais carregam sem erro de importação."""
    try:
        from chatbot import app, models, schema, database, auth, llm
        assert app is not None
        assert models is not None
        assert schema is not None
        assert database is not None
        assert auth is not None
        # llm pode falhar se credenciais não estão configuradas, mas não deve dar erro de sintaxe
        assert llm is not None
    except ImportError as e:
        # Falha esperada se dependências não estão instaladas
        print(f"⚠️ Erro de importação (esperado se Poetry não foi executado): {e}")
        raise


def test_fastapi_app():
    """Testa se a aplicação FastAPI foi criada corretamente."""
    from chatbot.app import app
    
    # Verifica se é uma instância de FastAPI
    from fastapi import FastAPI
    assert isinstance(app, FastAPI), "app não é uma instância de FastAPI"
    
    # Verifica se pelo menos a rota raiz existe
    routes = [route.path for route in app.routes]
    assert "/" in routes, "Rota raiz '/' não encontrada"
    
    print(f"✓ FastAPI app criada com sucesso")
    print(f"✓ Rotas disponíveis: {routes[:5]}...")  # Mostra primeiras 5


def test_root_endpoint():
    """Testa o endpoint raiz GET /."""
    from fastapi.testclient import TestClient
    from chatbot.app import app
    
    client = TestClient(app)
    response = client.get("/")
    
    assert response.status_code == 200, f"Esperado status 200, obteve {response.status_code}"
    assert "message" in response.json(), "Resposta não contém 'message'"
    assert "Olá Mundo" in response.json()["message"], "Mensagem não contém 'Olá Mundo'"
    
    print(f"✓ GET / retornou: {response.json()}")


def test_models_exist():
    """Testa se os modelos SQLAlchemy foram definidos corretamente."""
    from chatbot.models import User, Session, Message, Base
    
    # Verifica se as classes existem
    assert User is not None
    assert Session is not None
    assert Message is not None
    assert Base is not None
    
    # Verifica se os atributos esperados existem
    assert hasattr(User, "__tablename__"), "User não tem __tablename__"
    assert User.__tablename__ == "users", f"User.__tablename__ = {User.__tablename__}, esperado 'users'"
    
    assert hasattr(Session, "__tablename__"), "Session não tem __tablename__"
    assert Session.__tablename__ == "sessions", f"Session.__tablename__ = {Session.__tablename__}, esperado 'sessions'"
    
    assert hasattr(Message, "__tablename__"), "Message não tem __tablename__"
    assert Message.__tablename__ == "messages", f"Message.__tablename__ = {Message.__tablename__}, esperado 'messages'"
    
    print(f"✓ Modelos SQLAlchemy definidos corretamente")


def test_schemas_exist():
    """Testa se os schemas Pydantic foram definidos corretamente."""
    from chatbot.schema import (
        UserCreate, UserRead, UserLogin, Token,
        SessionCreate, SessionRead, MessageCreateRequest,
        MessageRead, ChatbotResponse,
    )
    
    # Verifica se as classes existem
    assert UserCreate is not None
    assert UserRead is not None
    assert UserLogin is not None
    assert Token is not None
    assert SessionCreate is not None
    assert SessionRead is not None
    assert MessageCreateRequest is not None
    assert MessageRead is not None
    assert ChatbotResponse is not None
    
    # Testa instanciação de um schema
    user_create = UserCreate(email="test@example.com", username="testuser", password="pass123")
    assert user_create.email == "test@example.com"
    assert user_create.username == "testuser"
    
    print(f"✓ Schemas Pydantic definidos corretamente")


if __name__ == "__main__":
    print("=" * 60)
    print("SMOKE TESTS - Validação de módulos e estrutura")
    print("=" * 60)
    
    try:
        print("\n[1/5] Testando imports...")
        test_imports()
        print()
        
        print("[2/5] Testando FastAPI app...")
        test_fastapi_app()
        print()
        
        print("[3/5] Testando endpoint raiz...")
        test_root_endpoint()
        print()
        
        print("[4/5] Testando modelos SQLAlchemy...")
        test_models_exist()
        print()
        
        print("[5/5] Testando schemas Pydantic...")
        test_schemas_exist()
        print()
        
        print("=" * 60)
        print("✓ Todos os testes passaram!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Erro: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

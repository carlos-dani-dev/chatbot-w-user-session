"""Router para endpoints de sessões de chat."""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from chatbot.models import User, Session as DBSession
from chatbot.schema import SessionCreate, SessionRead, SessionWithHistory
from chatbot.database import get_db
from chatbot.auth import decode_token

router = APIRouter(prefix="/sessions", tags=["Sessions"])
security = HTTPBearer(description="Token JWT no formato: Bearer <seu_token>")


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> User:
    """Extrai o usuário autenticado do token JWT."""
    token = credentials.credentials
    payload = decode_token(token)
    
    if not payload or "user_id" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("user_id")    
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário não encontrado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


@router.post("", response_model=SessionRead, status_code=status.HTTP_201_CREATED)
def create_session(
    session_data: SessionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Cria uma nova sessão de chat para o usuário autenticado."""
    new_session = DBSession(
        user_id=current_user.id,
        title=session_data.title,
    )
    
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    
    return new_session


@router.get("", response_model=list[SessionRead])
def list_sessions(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Lista todas as sessões do usuário autenticado."""
    sessions = db.query(DBSession).filter(DBSession.user_id == current_user.id).all()
    return sessions


@router.get("/{session_id}", response_model=SessionWithHistory)
def get_session(
    session_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Obtém uma sessão específica com seu histórico de mensagens."""
    session = db.query(DBSession).filter(
        DBSession.id == session_id,
        DBSession.user_id == current_user.id,
    ).first()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sessão não encontrada"
        )
    
    return session

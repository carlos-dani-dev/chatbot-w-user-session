"""Router para endpoints de mensagens e chat."""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from chatbot.models import User, Session as DBSession, Message
from chatbot.schema import MessageCreateRequest, MessageRead, ChatbotResponse
from chatbot.database import get_db
from chatbot.auth import decode_token
from chatbot.llm import get_llm

router = APIRouter(prefix="/sessions/{session_id}/messages", tags=["Messages"])
security = HTTPBearer(description="Token JWT no formato: Bearer <seu_token>")
SYSTEM_PROMPT = "Responda sem qualquer tipo de formatação extra e de maneira objetiva. Não utilize negrito."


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


@router.post("", response_model=ChatbotResponse, status_code=status.HTTP_201_CREATED)
def send_message(
    session_id: int,
    message_data: MessageCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Envia uma mensagem para uma sessão e obtém resposta do chatbot.
    Utiliza LangChain para processamento avançado de LLM.
    """
    # Verifica se sessão existe e pertence ao usuário
    session = db.query(DBSession).filter(
        DBSession.id == session_id,
        DBSession.user_id == current_user.id,
    ).first()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sessão não encontrada"
        )
    
    
    user_input = {"role": "user", "content": message_data.content}
    
    # Prepara histórico para a LLM
    history = db.query(Message).filter(Message.session_id == session_id).all()
    
    context_messages_for_llm = []

    # SYSTEM PROMPT adicionado para evitar formatação indevida das respostas da LLM
    context_messages_for_llm.append({
        "role": "system", 
        "content": SYSTEM_PROMPT
    })

    # Adiciona o histórico existente
    context_messages_for_llm.extend([
        {"role": msg.role, "content": msg.content}
        for msg in history
    ])
    
    formatted_context_list = [
        f"[{msg['role'].upper()}]: {msg['content']}"
        for msg in context_messages_for_llm
    ]
        
    # Junta todas as mensagens em uma única string
    context_string = "\n".join(formatted_context_list)
    
    # Gera resposta da LLM
    try:
        llm = get_llm()
        
        reply_text = llm.generate_response_with_context(
            user_input=user_input["content"], 
            context=context_string
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao gerar resposta do LLM: {str(e)}"
        )
    
    # Salva mensagem do usuário
    user_message = Message(
        name=current_user.username,
        role="user",
        content=message_data.content,
        session_id=session_id,
    )
    db.add(user_message)
    db.commit()
    db.refresh(user_message)
    
    # Salva resposta do assistente
    assistant_message = Message(
        name="Assistente",
        role="assistant",
        content=reply_text,
        session_id=session_id,
    )
    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)
    
    # Atualiza timestamp da sessão
    session.updated_at = datetime.utcnow()
    db.commit()
    
    return ChatbotResponse(
        session_id=session_id,
        message_id=assistant_message.id,
        reply=reply_text,
        role="assistant",
    )

@router.get("", response_model=list[MessageRead])
def get_messages(
    session_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):

    """Obtém todas as mensagens de uma sessão."""
    session = db.query(DBSession).filter(
        DBSession.id == session_id,
        DBSession.user_id == current_user.id,
    ).first()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sessão não encontrada"
        )
    
    messages = db.query(Message).filter(Message.session_id == session_id).all()
    return messages


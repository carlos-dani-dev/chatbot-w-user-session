import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Carrega o arquivo .env da pasta pai (raiz do projeto)
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


class ChatbotLLM:
    """Wrapper para integração com Gemini via LangChain."""

    def __init__(self, model_name: Optional[str] = None, api_key: Optional[str] = None):
        """
        Inicializa o LLM usando LangChain com Google Gemini.
        
        Args:
            model_name: Nome do modelo (ex: "gemini-pro"). Se None, usa padrão.
            api_key: Chave da API Gemini. Se None, tenta obter de env (GOOGLE_API_KEY).
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL")
        
        if not self.api_key:
            raise ValueError(
                "GOOGLE_API_KEY não configurado. "
                "Obtenha a chave em https://aistudio.google.com/app/api-keys e "
                "defina a variável de ambiente GOOGLE_API_KEY."
            )
        
        try:
            # Inicializar o modelo LangChain com Gemini
            self.llm = ChatGoogleGenerativeAI(
                model=self.model_name,
                google_api_key=self.api_key,
                temperature=0.7,  # Controlando criatividade
                top_p=0.95,       # Controlando diversidade
            )
        except Exception as e:
            raise RuntimeError(
                f"Falha ao inicializar LangChain com Google Gemini. "
                f"Verifique se GOOGLE_API_KEY está configurado corretamente. Erro: {str(e)}"
            ) from e
        
        # Inicializar o sistema de prompts com PromptTemplate
        self._setup_prompt_templates()

    def _setup_prompt_templates(self):
        """Configura os templates de prompt usando ChatPromptTemplate."""
        # Template padrão para conversa contextualizada
        self.conversation_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """Você é um assistente de chatbot amigável e profissional.
Responda às perguntas do usuário de forma clara, concisa e apropriada.
Mantenha um tom acessível e educado.
Se não souber a resposta, seja honesto e ofereça alternativas.""",
                ),
                ("human", "{user_input}"),
            ]
        )
        

    def generate_response(self, messages: list) -> str:
        """
        Gera uma resposta do LLM baseada no histórico de mensagens usando LangChain com PromptTemplate.
        
        Args:
            messages: Lista de dicts com 'role' e 'content' (formato padrão).
        
        Returns:
            Texto da resposta gerada.
        """
        try:
            # Extrai a última mensagem do usuário
            user_input = ""
            for msg in reversed(messages):
                if msg.get("role") == "user":
                    user_input = msg.get("content", "")
                    break
            
            if not user_input:
                raise ValueError("Nenhuma mensagem do usuário encontrada")
            
            # Cria a cadeia usando PromptTemplate
            chain = self.conversation_template | self.llm | StrOutputParser()
            
            # Invoca a cadeia com o input do usuário
            response = chain.invoke({"user_input": user_input})
            
            return response.strip()
        except Exception as e:
            raise RuntimeError(f"Erro ao gerar resposta do LLM com LangChain: {str(e)}") from e

    def generate_response_with_context(self, user_input: str, context: str = "") -> str:
        """
        Gera uma resposta considerando contexto adicional.
        
        Args:
            user_input: Pergunta ou entrada do usuário.
            context: Contexto adicional para a resposta.
        
        Returns:
            Resposta gerada.
        """
        try:
            # Criar um template customizado com contexto
            custom_template = ChatPromptTemplate.from_messages(
                [
                    (
                        "system",
                        """Você é um assistente amigável e profissional.
Responda usando o contexto fornecido quando relevante.
Contexto: {context}""",
                    ),
                    ("human", "{user_input}"),
                ]
            )
            
            chain = custom_template | self.llm | StrOutputParser()
            response = chain.invoke({
                "user_input": user_input,
                "context": context or "Sem contexto específico fornecido."
            })
            
            return response.strip()
        except Exception as e:
            raise RuntimeError(f"Erro ao gerar resposta com contexto: {str(e)}") from e



# Instância global do LLM (pode ser substituída por factory pattern se necessário)
_llm_instance: Optional[ChatbotLLM] = None


def get_llm() -> ChatbotLLM:
    """
    Retorna instância singleton do LLM.
    Inicializa na primeira chamada.
    """
    global _llm_instance
    if _llm_instance is None:
        _llm_instance = ChatbotLLM()
    return _llm_instance

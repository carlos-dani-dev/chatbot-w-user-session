"""
Arquivo de entrada para executar a API com Uvicorn.
Uso: python main.py
Ou:  poetry run python main.py
"""

import uvicorn
import os

if __name__ == "__main__":
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", "8000"))
    reload = os.getenv("API_RELOAD", "True").lower() == "true"
    
    uvicorn.run(
        "chatbot.app:app",
        host=host,
        port=port,
        reload=reload,
        log_level="info",
    )

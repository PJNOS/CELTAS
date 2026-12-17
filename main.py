import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE = Path(__file__).parent
app = FastAPI(title="CELTAS", version="0.1.0")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.get("/health")
def health():
    return {"status": "ok", "app": "CELTAS"}

@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")

# Próximos módulos:
# - autenticação de administradores
# - persistência PostgreSQL
# - integração autorizada com Kimura Events
# - importação manual acionada pelo botão no dashboard
# - histórico de provas e medalhas por atleta
# Não guardar credenciais Kimura no código nem no repositório.

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
TAREFAS = []

class Tarefa(BaseModel):
    titulo: str
    concluida: bool = False

@app.get("/tarefas")
def listar_tarefas():
    return {"tarefas": TAREFAS}

@app.post("/criar")
def criar_tarefa(tarefa: Tarefa):
    TAREFAS.append(tarefa.dict())
    return {"status": "Tarefa criada com sucesso", "tarefa": tarefa}

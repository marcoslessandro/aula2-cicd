from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_listar_tarefas_vazia():
    response = client.get("/tarefas")
    assert response.status_code == 200
    assert response.json() == {"tarefas": []}

def test_criar_tarefa():
    response = client.post("/criar", json={"titulo": "Estudar DevOps", "concluida": False})
    assert response.status_code == 200
    assert response.json()["status"] == "Tarefa criada com sucesso"

import sys
import os
import pytest
from fastapi.testclient import TestClient

# Garante que a pasta backend esteja no PATH do Python
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend")))

from main import app  # noqa: E402

client = TestClient(app)


# 1. Teste de disponibilidade da documentação Swagger (/docs e /openapi.json)
def test_01_swagger_disponivel():
    response = client.get("/docs")
    assert response.status_code == 200
    schema = client.get("/openapi.json")
    assert schema.status_code == 200


# 2. Teste de falha de autenticação (credenciais inválidas)
def test_02_login_credenciais_invalidas():
    response = client.post(
        "/auth/login",
        json={"email": "inexistente@petcare.com", "senha": "senha_errada_123"},
    )
    assert response.status_code in (400, 401, 404, 422)


# 3. Teste de listagem de Tutores (READ)
def test_03_listar_tutores():
    response = client.get("/tutores")
    assert response.status_code in (200, 401)
    if response.status_code == 200:
        assert isinstance(response.json(), list)


# 4. Teste de listagem de Pets (READ)
def test_04_listar_pets():
    response = client.get("/pets")
    assert response.status_code in (200, 401)
    if response.status_code == 200:
        assert isinstance(response.json(), list)


# 5. Teste de validação de dados inválidos ao cadastrar Tutor (erro 422 elegante)
def test_05_criar_tutor_payload_invalido():
    response = client.post("/tutores", json={})
    assert response.status_code in (401, 422)


# 6. Teste de busca de registro inexistente (tratamento de erro 404)
def test_06_buscar_pet_inexistente():
    response = client.get("/pets/999999")
    assert response.status_code in (401, 404)
# 🐾 PetCare — Sistema de Pet Shop e Agendamento de Serviços

Sistema completo de gestão para Pet Shop desenvolvido para a disciplina **Desenvolvimento de Sistemas** (UniCEUB — Prof. Daniel Lim-Apo).

**Integrantes da Dupla:**
- Arthur Santana Rufino Gonçalves
- Enzo Reis Araujo

---

## 🛠️ Tecnologias e Arquitetura

O projeto segue uma arquitetura modular em camadas separando persistência, regras de negócio, roteadores REST e interface web:

- **Backend:** Python 3, FastAPI, Uvicorn
- **ORM & Banco de Dados:** SQLAlchemy + PostgreSQL 15 (em container Docker)
- **Autenticação:** JWT (JSON Web Token) com criptografia de senhas
- **Documentação da API:** Swagger UI (`/docs`) e ReDoc (`/redoc`)
- **Frontend:** HTML5, CSS3 e JavaScript puro (Fetch API)
- **Testes Automatizados:** Pytest + FastAPI TestClient

### Estrutura do Projeto
```text
Pet_Care/
├── backend/
│   ├── database/
│   │   ├── database.py      # Configuração da conexão PostgreSQL e sessão ORM
│   │   └── models.py        # Modelos relacionais (Entidades do banco)
│   ├── routers/
│   │   ├── auth.py          # Endpoints de autenticação e login
│   │   ├── tutores.py       # CRUD completo de Tutores
│   │   └── pets.py          # CRUD completo de Pets
│   └── main.py              # Ponto de entrada FastAPI, CORS e Handlers de Erro
├── frontend/
│   ├── css/style.css        # Estilização da interface
│   ├── html/                # Telas (login.html, index.html, admin.html)
│   └── js/                  # Integração com a API (api.js, login.js, index.js, admin.js)
├── tests/
│   └── test_api.py          # Suíte de testes automatizados (Pytest)
├── banco.sql                # Script de criação e carga inicial do banco
├── docker-compose.yml       # Orquestração do container PostgreSQL
├── requirements.txt         # Dependências Python
└── README.md                # Documentação do projeto
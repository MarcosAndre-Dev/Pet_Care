import logging

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
import psycopg2

from routers import auth, pets, tutores

app = FastAPI(
    title="PetCare API",
    description="API RESTful do Sistema de Pet Shop e Agendamento de Serviços (PetCare) — UniCEUB.",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(tutores.router)
app.include_router(pets.router)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "erro": True,
            "codigo": exc.status_code,
            "detail": exc.detail,
            "rota": str(request.url.path),
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "erro": True,
            "codigo": 422,
            "detail": "Dados de entrada inválidos. Verifique os campos enviados.",
            "campos": exc.errors(),
        },
    )


@app.exception_handler(psycopg2.Error)
async def database_exception_handler(request: Request, exc: psycopg2.Error):
    logging.exception("Erro de banco de dados PostgreSQL")
    return JSONResponse(
        status_code=500,
        content={
            "erro": True,
            "codigo": 500,
            "detail": "Erro interno ao processar operação no banco de dados.",
        },
    )


@app.exception_handler(Exception)
async def erro_inesperado(request: Request, exc: Exception):
    logging.exception("Erro não tratado")
    return JSONResponse(
        status_code=500,
        content={
            "erro": True,
            "codigo": 500,
            "detail": "Erro interno do servidor",
        },
    )
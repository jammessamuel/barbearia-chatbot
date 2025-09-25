# main.py
# Este arquivo contém a lógica principal da aplicação FastAPI.

import uvicorn
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

# Importa as classes de modelo e a função de sessão
from models import Cliente, Agendamento, SessionLocal, create_tables

# Importa o `BaseModel` do Pydantic para validação de dados
from pydantic import BaseModel

# Importa a lógica do chatbot
from chatbot import get_haircut_suggestion
from passlib.context import CryptContext

# Inicializa o FastAPI
app = FastAPI(
    title="API da Barbearia",
    description="API para cadastro de clientes e agendamento de cortes de cabelo.",
)

# Configura o contexto de hashing de senha
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Pydantic Schemas: Definem a estrutura dos dados de entrada e saída da API
class ClienteCreate(BaseModel):
    """Esquema para criação de um novo cliente."""
    nome: str
    email: str
    senha: str
    quer_conversar: bool = True

class ClienteLogin(BaseModel):
    """Esquema para login de cliente."""
    email: str
    senha: str

class AgendamentoCreate(BaseModel):
    """Esquema para criação de um novo agendamento."""
    cliente_id: int
    horario_agendado: datetime
    tipo_corte: str

class ChatbotRequest(BaseModel):
    """Esquema para a requisição ao chatbot."""
    prompt: str

# Função para hashear a senha
def hash_password(password: str):
    return pwd_context.hash(password)

# Função para verificar a senha
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

# Função de dependência para obter a sessão do banco de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    """Executa a criação das tabelas na inicialização do servidor."""
    create_tables()

@app.get("/")
def home():
    """Rota inicial para verificar se a API está funcionando."""
    return {"mensagem": "Bem-vindo à API da Barbearia!"}

@app.post("/clientes/", response_model=ClienteCreate)
def create_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    """
    Rota para cadastrar um novo cliente.
    A senha é hasheada antes de ser salva no banco de dados.
    """
    # Verifica se o cliente já existe pelo email
    db_cliente = db.query(Cliente).filter(Cliente.email == cliente.email).first()
    if db_cliente:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado.")

    # Hasheia a senha do cliente
    hashed_password = hash_password(cliente.senha)

    db_cliente = Cliente(
        nome=cliente.nome,
        email=cliente.email,
        senha_hash=hashed_password,
        quer_conversar=cliente.quer_conversar
    )
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@app.post("/login/")
def login(cliente: ClienteLogin, db: Session = Depends(get_db)):
    """
    Rota para autenticar um cliente.
    Verifica a senha fornecida com a senha hasheada no banco.
    """
    db_cliente = db.query(Cliente).filter(Cliente.email == cliente.email).first()
    if not db_cliente:
        raise HTTPException(status_code=400, detail="E-mail ou senha inválidos.")
    
    if not verify_password(cliente.senha, db_cliente.senha_hash):
        raise HTTPException(status_code=400, detail="E-mail ou senha inválidos.")
        
    return {"mensagem": "Login bem-sucedido!"}

@app.post("/agendamentos/", response_model=AgendamentoCreate)
def create_agendamento(agendamento: AgendamentoCreate, db: Session = Depends(get_db)):
    """
    Rota para criar um novo agendamento.
    Verifica se o horário já está ocupado.
    """
    # Verifica se já existe um agendamento para o horário especificado
    existing_appointment = db.query(Agendamento).filter(
        Agendamento.horario_agendado == agendamento.horario_agendado
    ).first()

    if existing_appointment:
        raise HTTPException(
            status_code=400,
            detail="Horário já agendado. Por favor, escolha outro horário."
        )

    db_agendamento = Agendamento(
        cliente_id=agendamento.cliente_id,
        horario_agendado=agendamento.horario_agendado,
        tipo_corte=agendamento.tipo_corte
    )
    db.add(db_agendamento)
    db.commit()
    db.refresh(db_agendamento)
    return db_agendamento

@app.post("/chatbot/sugestoes-corte/")
def get_sugestao_corte(request: ChatbotRequest):
    """
    Rota para solicitar sugestões de corte de cabelo ao chatbot.
    """
    sugestao = get_haircut_suggestion(request.prompt)
    return {"sugestao": sugestao}

# Para rodar a aplicação via terminal, execute:
# uvicorn main:app --reload



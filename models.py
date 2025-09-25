

from sqlalchemy import create_engine, Column, Integer, String, Boolean, DATETIME
from sqlalchemy.orm import declarative_base, sessionmaker

# Importa as variáveis de ambiente
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# cria um "motor" de banco de dados
engine = create_engine(DATABASE_URL)

#  declarative_base() é uma classe base da qual classes ORM herdarão.
Base = declarative_base()

#Cria uma sessão do banco de dados 
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Cliente(Base):

    '''
    Tabela de agendamentos no bganco de dados 
    '''

    __tablename__ = 'clientes'

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    senha_hash = Column(String) # armazena a senha de forma segura 
    # opção de quewr conversar ou não 
    quer_conversar = Column(Boolean, default=False)

class Agendamento(Base):

    '''
    Tabela de agendamentos no bganco de dados 
    '''

    __tablename__ = 'agendamentos'

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer)  # Chave estrangeira para o cliente
    horario_agendado = Column(DateTime)
    tipo_corte = Column(String)

# Funça2o para criar as tabelas no bancon de dados , se eklas aionda não existirem
def create_tables():
    '''
    Cria as tabelas definidas pelas classes acima do banco de dados .
    '''

    print('Criando tabelas no bancop de dados..')
    Base.metadata.create_all(bind=engine)
    print('Tabelas criadas com sucesso!')

# Para rodas este arquivo diretamente e criar as tabelas 

if __name__ == "__main__":
    create_tables()
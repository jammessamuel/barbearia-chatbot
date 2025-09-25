# Barbearia Online

Este é um projeto **full-stack** de uma barbearia online, onde os clientes podem agendar cortes, conversar com um chatbot de estilo e o barbeiro pode visualizar todos os agendamentos e informações dos clientes através de um dashboard.

---

## 🚀 Recursos Principais
- **Cadastro e Login de Clientes**: Os clientes podem criar uma conta com suas informações e uma senha segura (criptografada).  
- **Agendamento de Cortes**: Clientes podem marcar um horário, com validação para evitar agendamentos em horários já ocupados.  
- **Chatbot de Sugestões**: Um chatbot inteligente, alimentado pela API do Gemini, oferece sugestões de cortes de cabelo com base nas preferências do cliente.  
- **Dashboard do Barbeiro**: Uma interface para o barbeiro visualizar a lista completa de clientes e agendamentos.  

---

## 🛠️ Tecnologias Utilizadas

### Backend
- Python  
- FastAPI (para a API REST)  
- SQLAlchemy (ORM para o banco de dados)  
- Passlib (para criptografia de senha)  
- Uvicorn (servidor web ASGI)  
- Python-dotenv (para variáveis de ambiente)  
- Google-generativeai (para integração com a API do Gemini)  

### Frontend
- HTML, CSS e JavaScript  
- Tailwind CSS (para um design moderno e responsivo)  

### Banco de Dados
- PostgreSQL  

---

## 📋 Pré-requisitos
Certifique-se de que você tem o seguinte instalado em seu sistema:
- Python **3.8+**  
- PostgreSQL  
- Gerenciador de pacotes **pip**  

---

## ⚙️ Instalação e Configuração

### 1. Configurar o Banco de Dados
Abra seu cliente PostgreSQL e crie o banco de dados do projeto:
```sql
CREATE DATABASE barbearia_db;


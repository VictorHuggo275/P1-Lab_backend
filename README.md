Segue um **README completo**, pronto pra copiar pro seu projeto 👇

---

# 🎬 API de Filmes

API REST desenvolvida com **FastAPI** e **MongoDB**, com operações de CRUD para gerenciamento de filmes.

---

## Tecnologias utilizadas

* Python 3.12
* FastAPI
* Uvicorn
* MongoDB
* PyMongo
* Docker (para o banco)

---

## Estrutura do projeto

```bash
P1 Lab_backend/
│
├── app/
│   ├── repositories/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   └── main.py
│
├── .gitignore
├── docker-compose.yml
├── README.md
└── requirements.txt
```

---

## Como executar o projeto (Windows)

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repo.git
cd P1 Lab_backend
```

---

### 2. Criar e ativar o ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

---

### 4. Subir o MongoDB com Docker

```bash
docker-compose up
```

O MongoDB vai rodar em:

```
mongodb://localhost:27018
```

---

### 5. Rodar a API

```bash
uvicorn app.main:app --reload
```

---

## Acessar a API

* Documentação interativa (Swagger):

```
http://127.0.0.1:8000/docs
```

* OpenAPI JSON:

```
http://127.0.0.1:8000/openapi.json
```
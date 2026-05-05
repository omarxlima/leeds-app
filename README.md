# Lead Automation Platform

Plataforma de automação de captação e qualificação de leads (FastAPI + Celery + Redis + PostgreSQL). O código segue uma árvore **domain / services / infra / workers** orientada a especificações de comportamento.

**Stack:** API REST (FastAPI), filas (Celery + Redis), persistência (Postgres), workers em processo separado.

---

## Como subir o projeto

### 1. Requesitos

**Pré-requisitos:** Python 3.11+, PostgreSQL e Redis acessíveis na máquina (serviços locais ou remotos).

1. Crie o banco (ex.: `createdb leads` ou equivalente) e um usuário com permissão de escrita.

2. Configure o ambiente (na raiz do repositório):

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Crie um arquivo `.env` com URLs apontando para **localhost** (ajuste usuário, senha e porta do Postgres se necessário):

   ```env
   DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/leads
   CELERY_BROKER_URL=redis://localhost:6379/0
   CELERY_RESULT_BACKEND=redis://localhost:6379/1
   ```

4. Suba a API (um terminal):

   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. Suba o worker Celery (outro terminal, mesmo venv e mesmo `.env`):

   ```bash
   celery -A app.workers.celery_app:celery_app worker --loglevel=info
   ```

Garanta que Postgres e Redis já estejam aceitando conexões antes de iniciar a API e o worker.

---

### 2. Com Docker

1. Copie as variáveis de ambiente (valores já usam os hostnames da rede Docker):

   ```bash
   cp .env.example .env
   ```

   Dentro dos containers, `DATABASE_URL` usa o host `postgres` e o Celery usa `redis`. No **host**, o Postgres do compose está exposto na porta **5433** (`localhost:5433`) para reduzir conflito com um Postgres local na 5432.

2. Suba todos os serviços:

   ```bash
   docker compose up --build
   ```

---

## Documentação da API

Com a API no ar (`http://localhost:8000` por padrão):

| Recurso | URL |
|--------|-----|
| **Swagger UI** (testar endpoints) | [http://localhost:8000/docs](http://localhost:8000/docs) |
| **ReDoc** | [http://localhost:8000/redoc](http://localhost:8000/redoc) |
| **OpenAPI JSON** | [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json) |

**Sanidade:** `GET /health`  
**Exemplo de negócio:** `POST /leads` com JSON `nome`, `telefone`, `origem` (telefone duplicado → `409`).

---

## Resumo do projeto

- **Objetivo:** receber leads, classificar, disparar automações e integrar com canais (WhatsApp, e-mail, webhooks, CRM) — em evolução.
- **Fluxo desejado:** lead entra → persiste → classificação / score → workflow → mensagens e logs.
- **Estrutura de pastas:**

  ```
  app/
   ├── domain/     # regras de domínio
   ├── specs/      # especificações de comportamento
   ├── services/   # casos de uso
   ├── schemas/    # contratos HTTP (Pydantic)
   ├── infra/      # banco, utilitários (ex.: espera do Postgres)
   └── workers/    # Celery (tarefas assíncronas)
  ```

- **Spec principal já refletida na API:** criar lead com telefone único; após criar, uma task Celery atualiza o score (stub de classificação).

Integrações futuras e roadmap mais amplo continuam alinhados à visão de *Spec-Driven Design* (input, regras, output, efeitos colaterais por funcionalidade).

---

## Testes

```bash
pytest
```

---

## Licença

MIT

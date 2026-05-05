# 🚀 Lead Automation Platform (Spec-Driven Design)

Sistema de automação de captação, qualificação e atendimento de leads com integração a canais externos (WhatsApp, email, APIs), baseado em arquitetura orientada a especificações (**Spec-Driven Design**).

---

# 📌 1. Visão Geral

Este sistema permite:

* Captar leads de múltiplas fontes
* Classificar automaticamente (IA ou regras)
* Executar automações (workflows)
* Integrar com serviços externos
* Monitorar e escalar operações

---

# 🎯 2. Problema

Empresas (ex: escritórios de advocacia, serviços locais) enfrentam:

* Leads não respondidos
* Tempo alto de atendimento
* Falta de organização
* Perda de oportunidades

---

# 💡 3. Solução

Uma plataforma que:

1. Recebe leads automaticamente
2. Processa e classifica
3. Executa ações (mensagem, CRM, etc.)
4. Mantém histórico e métricas

---

# 🧠 4. Abordagem: Spec-Driven Design

O sistema é guiado por **especificações de comportamento**, não apenas código.

Cada funcionalidade é definida por:

* Input esperado
* Regras de negócio
* Output esperado
* Efeitos colaterais (side effects)

---

# 🧩 5. Domínios do Sistema

## 5.1 Lead

Representa um potencial cliente.

**Atributos:**

* id
* nome
* telefone
* origem
* status (novo, qualificado, perdido)
* score

---

## 5.2 Atendimento

Gerencia interação com o lead.

---

## 5.3 Automação

Define workflows automáticos.

---

## 5.4 Integração

Responsável por comunicação com APIs externas.

---

# ⚙️ 6. Especificações (Specs)

---

## 📌 Spec: Criar Lead

**Input:**

```json
{
  "nome": "João",
  "telefone": "999999999",
  "origem": "landing_page"
}
```

**Regras:**

* Telefone obrigatório
* Não duplicar leads

**Output:**

* Lead criado no banco

**Side Effects:**

* Disparar workflow de boas-vindas

---

## 📌 Spec: Classificar Lead

**Input:**

* Lead existente

**Regras:**

* Score baseado em:

  * origem
  * interação
  * palavras-chave

**Output:**

* Atualização do score

---

## 📌 Spec: Enviar Mensagem

**Input:**

* ID do lead
* Template

**Regras:**

* Validar canal disponível

**Output:**

* Mensagem enviada

**Side Effects:**

* Log de envio

---

## 📌 Spec: Executar Workflow

**Input:**

* Evento (ex: lead_created)

**Regras:**

* Executar sequência de ações

**Output:**

* Execução registrada

---

# 🔄 7. Fluxo Principal

```mermaid
graph TD
A[Lead entra] --> B[Salvar no banco]
B --> C[Classificar]
C --> D[Disparar workflow]
D --> E[Enviar mensagem]
E --> F[Registrar log]
```

---

# 🏗️ 8. Arquitetura

```
app/
 ├── domain/        # Regras de negócio
 ├── specs/         # Especificações
 ├── services/      # Casos de uso
 ├── infra/         # Banco, APIs externas
 ├── workers/       # Processamento assíncrono
 └── api/           # Endpoints
```

---

# 🔌 9. Integrações

* WhatsApp API
* Email SMTP
* Webhooks
* CRM externo

---

# 🐳 10. Execução com Docker

## Stack local

| Componente | Tecnologia | Papel |
|------------|------------|--------|
| API | FastAPI + Uvicorn | HTTP síncrono, validação, persistência |
| Worker | Celery | Tarefas assíncronas (ex.: pós-criação de lead) |
| Fila | Redis | Broker e backend de resultados do Celery |
| Banco | PostgreSQL | Dados de leads |
| Ambiente | Docker Compose | Rede isolada entre serviços |

Variáveis principais (veja [.env.example](.env.example)):

* `DATABASE_URL` — URL SQLAlchemy (`postgresql+psycopg://…@postgres:5432/leads` dentro da rede Docker)
* `CELERY_BROKER_URL` — Redis broker (`redis://redis:6379/0`)
* `CELERY_RESULT_BACKEND` — Redis para resultados (`redis://redis:6379/1`)

Antes do primeiro `up`, copie o exemplo de ambiente:

```bash
cp .env.example .env
```

O Postgres é publicado na porta **5433** do host (`5433:5432`) para evitar conflito com um PostgreSQL já instalado na 5432. Dentro dos containers continue usando o hostname `postgres` e a porta interna `5432`.

## Subir o ambiente

```bash
docker compose up --build
```

## Verificação rápida

* `GET http://localhost:8000/health` — status da API
* `POST http://localhost:8000/leads` — JSON com `nome`, `telefone`, `origem` (spec *Criar Lead*); telefone duplicado responde `409`

---

# 🧪 11. Testes

```bash
pytest
```

---

# 📊 12. Observabilidade

* Logs estruturados
* Monitoramento de filas
* Métricas de execução

---

# 🔐 13. Requisitos Não Funcionais

* Escalabilidade (fila + workers)
* Baixa latência
* Resiliência (retry automático)
* Segurança (auth + validação)

---

# 🚀 14. Roadmap

* [ ] Dashboard web
* [ ] IA mais avançada
* [ ] Integração com pagamentos
* [ ] Multi-tenant (SaaS)

---

# 🧑‍💻 15. Contribuição

1. Fork
2. Criar branch
3. Commit
4. Pull request

---

# 📄 16. Licença

MIT

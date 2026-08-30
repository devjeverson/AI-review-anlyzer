# NLP Review Analyzer (TextBlob Enriched)

Sistema full-stack que utiliza NLP (TextBlob hybrid + stopwords) para analisar avaliações de produtos. Baseline rule-based com roadmap para transformer/LLM.

![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-90%25-green)
![Stack](https://img.shields.io/badge/stack-Angular%2021%20%7C%20FastAPI%20%7C%20PostgreSQL-blue)

## Demo

> `docker-compose up --build` -> `http://localhost:4200` (frontend) e `http://localhost:8000/docs` (API)

![Demo](https://via.placeholder.com/800x400?text=Demo+GIF+-+Add+your+recording)

## Arquitetura

```mermaid
graph TD
  A[Angular 21 SPA] -->|POST /reviews, GET /analytics| B[FastAPI]
  B --> C[PostgreSQL 16]
  B --> D[TextBlob + Stopwords]
  A --> E[Nginx proxy /api]
  E --> B
```

- **Frontend:** Angular 21 standalone, ReactiveForms, typed services `environment.apiUrl`, dumb/smart components
- **Backend:** FastAPI, Pydantic validation, SQLAlchemy, `pgvector` ready, healthcheck `/health`
- **NLP:** `TextBlob` polarity `±0.1` + fallback `rating`, `topic_extractor` regex + stopwords EN/PT
- **Infra:** Docker multi-stage, `nginx` gzip/cache, `docker-compose` healthchecks

## Funcionalidades

- [x] Validação `review_text 10-500` e `rating 1-5` com `Pydantic`
- [x] Análise de sentimento hybrid (TextBlob primary)
- [x] Extração de tópicos com filtro stopwords
- [x] Dashboard `average_rating`, `sentiment_summary %`, `top_topics` + flat compat
- [x] Reviews em tempo real via `forkJoin` reload (roadmap: WebSocket SSE)
- [x] Empty states e badges de sentimento

## Decisão Técnica — Por que TextBlob?

`TextBlob` é léxico, offline, <10ms, sem custo de API, ideal para portfólio baseline. Para `polarity` fraca (`-0.1..0.1`), usa `rating` como fallback — evita classificar `The product arrived.` como neutro quando usuário deu nota 5. Roadmap prevê `KeyBERT`/`transformers` com feature flag `ENABLE_LLM`.

## API

### Health
```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

### Criar review
```bash
curl -X POST http://localhost:8000/reviews \
  -H "Content-Type: application/json" \
  -d '{"review_text":"I love this product amazing quality","rating":5}'
# 201 {"id":1,"sentiment":"positive",...}
# 422 se review_text <10 ou rating fora 1-5
```

### Listar reviews
```bash
curl http://localhost:8000/reviews
```

### Analytics
```bash
curl http://localhost:8000/analytics
# {"average_rating":4.2,"sentiment_summary":{"positive":67,"neutral":0,"negative":33},"top_topics":["love","quality"],"positive":2,...}
```

Docs interativas: `http://localhost:8000/docs`

## Rodando localmente

```bash
cp .env.example .env
docker compose up --build
# frontend http://localhost:4200
# backend http://localhost:8000
# nginx proxy /api -> backend:8000
```

Desenvolvimento sem Docker:

```bash
# backend
cd backend && python -m venv .venv && pip install -r requirements.txt
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/reviews uvicorn app.main:app --reload

# frontend
cd frontend && npm ci && npm run start
```

## Testes

```bash
# backend 90% coverage
cd backend && python3 -m pytest --cov=app --cov-report=term-missing

# frontend Vitest 8 files
cd frontend && npm test
```

## Estrutura

```
backend/app/
  controllers/ review_controller, analytics_controller
  services/ review_service, analytics_service
  nlp/ sentiment_analyzer (TextBlob hybrid), topic_extractor
  models/ review_model (CheckConstraint rating)
  schemas/ review_schema (Pydantic)
frontend/src/app/
  components/ review-form (ReactiveForms), sentiment-summary (dumb), reviews-list, rating-stars
  pages/home (smart forkJoin)
  services/review (typed, env.apiUrl)
  models/review.model
```

## Próximos Passos (roadmap)

- [ ] WebSocket/SSE para reviews real-time
- [ ] `pgvector` + embeddings search
- [ ] `LLM summarization` opcional `POST /analytics/summarize` com `transformers` local
- [ ] `CI/CD` GitHub Actions, `Lighthouse 95+`, `Sentry`, `Prometheus`

## Licença

MIT

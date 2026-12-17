# NexaRetail Orders API — developer handoff

This is application source supplied by the fictional NexaRetail development team.

## Run
```bash
uv sync --locked
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Test
```bash
uv run pytest
```

## Endpoints
- GET /health
- GET /info
- POST /orders

Example POST body:
```json
{"customer_id":"cust-101","item_sku":"SKU-RED-01","quantity":2}
```

Training application only; no database, payment provider, or external inventory service.

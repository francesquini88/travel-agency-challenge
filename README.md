# Travel Agency Challenge

Sistema de cadastro de lotes enviados por agências de turismo. Cada lote contém viagens, reservas, viajantes, passeios e hospedagens opcionais.

## Execução

Pré-requisitos: Git, Docker e Docker Compose.

```bash
docker compose up --build
```

API de importação: http://localhost:8000/docs

Serviços especializados: http://localhost:8001/docs

## Importar um lote

```bash
curl -X POST http://localhost:8000/imports -H 'Content-Type: application/json' --data-binary @examples/batch.json
```

O retorno informa o identificador da agência e a quantidade de entidades cadastradas.

## Testes locais

Com Python 3.13 e uv instalados:

```bash
uv sync
uv run pytest
```

Para encerrar o ambiente: `docker compose down`. Para remover também os dados locais: `docker compose down -v`.

Os dados de exemplo são fictícios. Ambiente exclusivo para desenvolvimento local.


## Gerar dados de exemplo

Com Python instalado, execute:

```bash
python scripts/generate_batch.py --trips 2 --reservations 3 --travelers 2 --hotels 0
```

O arquivo `examples/generated.json` pode ser enviado ao mesmo endpoint de importação.
Para visualizar os serviços: `docker compose ps`. Para acompanhar os logs: `docker compose logs -f api partners`.

No PowerShell, também é possível importar o exemplo com:

```powershell
Invoke-RestMethod -Method Post -Uri "http://localhost:8000/imports" -ContentType "application/json" -InFile "examples/batch.json"
```

#!/bin/sh
# Sobe a API. Na primeira vez (volume novo), gera o índice vetorial dos documentos oficiais,
# sem internet: os textos e o modelo de embeddings já estão na imagem.
set -eu
INDEX="${RAG_VECTOR_DB_PATH:-data/vector_store.db}"
if [ ! -s "$INDEX" ]; then
    echo "Trokim: gerando o índice vetorial em $INDEX (só na primeira subida)..."
    python -m app.services.ingestion_service
fi
exec uvicorn app.main:app --host 0.0.0.0 --port 8000

"""Carga do modelo de machine learning embarcado no back-end."""
import json
import os
from functools import lru_cache
from pathlib import Path

import joblib
from sklearn.pipeline import Pipeline

PASTA_MODELO = Path(__file__).resolve().parent
CAMINHO_MODELO_PADRAO = PASTA_MODELO / "modelo_predicao_compra.pkl"
CAMINHO_METADADOS = PASTA_MODELO / "metadados_modelo.json"


def caminho_modelo() -> Path:
    """Caminho do modelo em uso.

    A variável de ambiente MODELO_PATH permite apontar para um modelo candidato,
    por exemplo para validá-lo com o PyTest antes de substituir o modelo atual.
    """
    return Path(os.environ.get("MODELO_PATH", CAMINHO_MODELO_PADRAO))


@lru_cache(maxsize=1)
def carregar_modelo() -> Pipeline:
    """Carrega o pipeline (pré-processamento + modelo) uma única vez.

    Segurança: arquivos .pkl podem executar código ao serem carregados, por isso
    só é carregado o modelo versionado no repositório, nunca um arquivo enviado por usuário.
    """
    return joblib.load(caminho_modelo())


@lru_cache(maxsize=1)
def carregar_metadados() -> dict:
    """Metadados do modelo exportado pelo notebook (versões, hiperparâmetros e métricas)."""
    return json.loads(CAMINHO_METADADOS.read_text(encoding="utf-8"))

"""Fixtures compartilhadas pelos testes."""
from pathlib import Path

import pandas as pd
import pytest

from model.loader import carregar_modelo

PASTA_GOLDEN = Path(__file__).resolve().parent / "golden"


@pytest.fixture(scope="session")
def modelo():
    return carregar_modelo()


@pytest.fixture(scope="session")
def dados_teste():
    """Conjunto de teste congelado: sessões que o modelo nunca viu no treino."""
    X = pd.read_csv(PASTA_GOLDEN / "X_teste.csv")
    y = pd.read_csv(PASTA_GOLDEN / "y_teste.csv").squeeze("columns")
    return X, y


@pytest.fixture(scope="session")
def cliente():
    from app import app

    app.config.update(TESTING=True)
    return app.test_client()


@pytest.fixture
def sessao_valida():
    return {
        "administrative": 2, "administrative_duration": 60,
        "informational": 0, "informational_duration": 0,
        "product_related": 30, "product_related_duration": 1200,
        "bounce_rates": 0.0, "exit_rates": 0.015, "page_values": 40,
        "special_day": 0, "month": "Nov", "operating_systems": 2, "browser": 2,
        "region": 1, "traffic_type": 2, "visitor_type": "Returning_Visitor", "weekend": False,
    }

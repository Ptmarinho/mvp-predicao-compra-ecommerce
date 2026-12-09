"""Portão de qualidade do modelo.

Estes testes impedem a implantação de um modelo que não atenda aos requisitos
mínimos de desempenho. Para validar um modelo candidato antes de substituí-lo
(PowerShell):

    $env:MODELO_PATH = "caminho\\do\\novo_modelo.pkl"; pytest tests/test_modelo.py
"""
import pytest
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

from model.avaliacao import REQUISITOS_MINIMOS, calcular_metricas, requisitos_nao_atendidos


@pytest.fixture(scope="module")
def metricas_modelo(modelo, dados_teste):
    X, y = dados_teste
    return calcular_metricas(modelo, X, y)


@pytest.mark.parametrize("metrica", REQUISITOS_MINIMOS)
def test_modelo_atende_requisito_minimo(metricas_modelo, metrica):
    minimo = REQUISITOS_MINIMOS[metrica]
    obtido = metricas_modelo[metrica]
    assert obtido >= minimo, f"{metrica} = {obtido:.3f}, abaixo do mínimo exigido de {minimo:.2f}"


def test_modelo_atende_todos_os_requisitos(metricas_modelo):
    assert requisitos_nao_atendidos(metricas_modelo) == {}


def test_portao_barra_modelo_ruim(dados_teste):
    """Um modelo que sempre responde "não compra" (acurácia de ~84%) precisa ser barrado."""
    X, y = dados_teste
    modelo_ruim = make_pipeline(
        OneHotEncoder(handle_unknown="ignore"), DummyClassifier(strategy="most_frequent")
    ).fit(X, y)
    reprovados = requisitos_nao_atendidos(calcular_metricas(modelo_ruim, X, y))
    assert set(reprovados) == set(REQUISITOS_MINIMOS)


def test_modelo_aceita_dados_no_formato_do_dataset(modelo, dados_teste):
    X, _ = dados_teste
    probabilidades = modelo.predict_proba(X.head(10))[:, 1]
    assert ((probabilidades >= 0) & (probabilidades <= 1)).all()

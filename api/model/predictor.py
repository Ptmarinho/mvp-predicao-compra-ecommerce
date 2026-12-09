"""Predição da intenção de compra a partir dos dados de uma sessão."""
from dataclasses import dataclass

import pandas as pd

from model.loader import carregar_metadados, carregar_modelo


@dataclass(frozen=True)
class Predicao:
    compra: bool
    probabilidade: float


def predizer(sessao: dict) -> Predicao:
    """Recebe os atributos da sessão (nomes iguais aos do dataset) e devolve a predição."""
    colunas = carregar_metadados()["atributos"]
    entrada = pd.DataFrame([sessao], columns=colunas)
    modelo = carregar_modelo()
    classe = int(modelo.predict(entrada)[0])
    probabilidade = float(modelo.predict_proba(entrada)[0, 1])
    return Predicao(compra=bool(classe), probabilidade=round(probabilidade, 4))

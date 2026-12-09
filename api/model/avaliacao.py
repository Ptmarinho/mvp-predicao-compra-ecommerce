"""Requisitos mínimos de desempenho que um modelo precisa atender para ser implantado."""
import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score

# Limites definidos a partir do problema de negócio (ver docs/decisoes.md):
# - F1: equilíbrio entre não desperdiçar abordagens e não perder compradores;
# - Recall: capturar ao menos 70% dos compradores, que são o que gera receita;
# - Precisão: no máximo 1 abordagem desperdiçada para cada acerto;
# - ROC-AUC: boa capacidade de ordenar sessões por chance de compra.
REQUISITOS_MINIMOS = {
    "f1": 0.60,
    "recall": 0.70,
    "precisao": 0.50,
    "roc_auc": 0.88,
}


def calcular_metricas(modelo, X: pd.DataFrame, y: pd.Series) -> dict:
    """Calcula as métricas usadas nos requisitos de desempenho."""
    previsto = modelo.predict(X)
    probabilidade = modelo.predict_proba(X)[:, 1]
    return {
        "f1": f1_score(y, previsto, zero_division=0),
        "recall": recall_score(y, previsto, zero_division=0),
        "precisao": precision_score(y, previsto, zero_division=0),
        "roc_auc": roc_auc_score(y, probabilidade),
    }


def requisitos_nao_atendidos(metricas: dict) -> dict:
    """Métricas abaixo do mínimo exigido (vazio quando o modelo pode ser implantado)."""
    return {
        nome: round(metricas[nome], 4)
        for nome, minimo in REQUISITOS_MINIMOS.items()
        if metricas[nome] < minimo
    }

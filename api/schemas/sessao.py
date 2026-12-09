"""Esquemas de entrada e saída da API, com validação dos dados recebidos."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Mes = Literal["Jan", "Feb", "Mar", "Apr", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
TipoVisitante = Literal["Returning_Visitor", "New_Visitor", "Other"]


class SessaoEntrada(BaseModel):
    """Dados de comportamento de uma sessão de navegação.

    Os nomes em snake_case são convertidos para os nomes originais do dataset
    (serialization_alias) antes de chegar ao modelo.
    """

    model_config = ConfigDict(extra="forbid")

    administrative: int = Field(0, ge=0, le=1000, serialization_alias="Administrative",
                                description="Páginas administrativas vistas")
    administrative_duration: float = Field(0, ge=0, le=86400, serialization_alias="Administrative_Duration",
                                           description="Tempo em páginas administrativas (s)")
    informational: int = Field(0, ge=0, le=1000, serialization_alias="Informational",
                               description="Páginas informativas vistas")
    informational_duration: float = Field(0, ge=0, le=86400, serialization_alias="Informational_Duration",
                                          description="Tempo em páginas informativas (s)")
    product_related: int = Field(1, ge=0, le=5000, serialization_alias="ProductRelated",
                                 description="Páginas de produto vistas")
    product_related_duration: float = Field(0, ge=0, le=86400, serialization_alias="ProductRelated_Duration",
                                            description="Tempo em páginas de produto (s)")
    bounce_rates: float = Field(0, ge=0, le=1, serialization_alias="BounceRates",
                                description="Taxa média de rejeição das páginas (0 a 1)")
    exit_rates: float = Field(0, ge=0, le=1, serialization_alias="ExitRates",
                              description="Taxa média de saída das páginas (0 a 1)")
    page_values: float = Field(0, ge=0, le=10000, serialization_alias="PageValues",
                               description="Valor médio das páginas visitadas")
    special_day: float = Field(0, ge=0, le=1, serialization_alias="SpecialDay",
                               description="Proximidade de data comemorativa (0 a 1)")
    month: Mes = Field("Nov", serialization_alias="Month", description="Mês da sessão")
    operating_systems: int = Field(2, ge=1, le=50, serialization_alias="OperatingSystems",
                                   description="Código do sistema operacional")
    browser: int = Field(2, ge=1, le=50, serialization_alias="Browser", description="Código do navegador")
    region: int = Field(1, ge=1, le=50, serialization_alias="Region", description="Código da região")
    traffic_type: int = Field(2, ge=1, le=50, serialization_alias="TrafficType",
                              description="Código da origem do tráfego")
    visitor_type: TipoVisitante = Field("Returning_Visitor", serialization_alias="VisitorType",
                                        description="Tipo de visitante")
    weekend: bool = Field(False, serialization_alias="Weekend", description="Sessão no fim de semana?")

    def para_modelo(self) -> dict:
        """Dados no formato esperado pelo pipeline (nomes do dataset, Weekend como 0/1)."""
        dados = self.model_dump(by_alias=True)
        dados["Weekend"] = int(dados["Weekend"])
        return dados


class PredicaoSaida(BaseModel):
    compra: bool = Field(description="O modelo prevê que a sessão vai terminar em compra?")
    probabilidade: float = Field(description="Probabilidade estimada de compra (0 a 1)")
    mensagem: str = Field(description="Resultado em linguagem simples")


class ModeloSaida(BaseModel):
    modelo: str
    transformacao_numerica: str
    hiperparametros: dict
    metricas_teste: dict
    versoes: dict

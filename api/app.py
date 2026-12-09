"""API da Predição de Compra em E-commerce.

Carrega o modelo de machine learning embarcado e expõe a predição para o front-end.
Documentação interativa (Swagger) em http://127.0.0.1:5000/openapi/swagger
"""
from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from model.loader import carregar_metadados, carregar_modelo
from model.predictor import predizer
from schemas.sessao import ModeloSaida, PredicaoSaida, SessaoEntrada

info = Info(
    title="API de Predição de Compra em E-commerce",
    version="1.0.0",
    description="Prevê se uma sessão de navegação vai terminar em compra.",
)
app = OpenAPI(__name__, info=info)
CORS(app)

tag_documentacao = Tag(name="Documentação", description="Documentação da API")
tag_predicao = Tag(name="Predição", description="Predição da intenção de compra")
tag_modelo = Tag(name="Modelo", description="Informações sobre o modelo em uso")

carregar_modelo()  # carrega na inicialização: um modelo inválido impede a API de subir


@app.get("/", tags=[tag_documentacao])
def documentacao():
    """Redireciona para a documentação Swagger."""
    return redirect("/openapi/swagger")


@app.post("/predicao", tags=[tag_predicao], responses={200: PredicaoSaida})
def prever_compra(body: SessaoEntrada):
    """Recebe os dados de uma sessão e retorna a predição de compra."""
    resultado = predizer(body.para_modelo())
    mensagem = (
        "Chance de compra relevante: vale acionar a abordagem."
        if resultado.compra
        else "Chance de compra baixa: não acionar a abordagem."
    )
    saida = PredicaoSaida(compra=resultado.compra, probabilidade=resultado.probabilidade, mensagem=mensagem)
    return saida.model_dump(), 200


@app.get("/modelo", tags=[tag_modelo], responses={200: ModeloSaida})
def informacoes_modelo():
    """Retorna o algoritmo, os hiperparâmetros e as métricas do modelo em uso."""
    metadados = carregar_metadados()
    return ModeloSaida(**{campo: metadados[campo] for campo in ModeloSaida.model_fields}).model_dump(), 200


if __name__ == "__main__":
    app.run(debug=True)

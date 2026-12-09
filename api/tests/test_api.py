"""Testes da integração entre a API e o modelo."""


def test_predicao_retorna_classe_e_probabilidade(cliente, sessao_valida):
    resposta = cliente.post("/predicao", json=sessao_valida)
    assert resposta.status_code == 200
    corpo = resposta.get_json()
    assert set(corpo) == {"compra", "probabilidade", "mensagem"}
    assert 0 <= corpo["probabilidade"] <= 1


def test_sessao_com_rejeicao_imediata_nao_compra(cliente):
    sessao = {"product_related": 1, "product_related_duration": 0, "bounce_rates": 0.2, "exit_rates": 0.2}
    resposta = cliente.post("/predicao", json=sessao)
    assert resposta.status_code == 200
    assert resposta.get_json()["compra"] is False


def test_valor_negativo_e_rejeitado(cliente, sessao_valida):
    sessao_valida["product_related"] = -5
    assert cliente.post("/predicao", json=sessao_valida).status_code == 422


def test_campo_desconhecido_e_rejeitado(cliente, sessao_valida):
    sessao_valida["cpf"] = "000.000.000-00"
    assert cliente.post("/predicao", json=sessao_valida).status_code == 422


def test_informacoes_do_modelo(cliente):
    resposta = cliente.get("/modelo")
    assert resposta.status_code == 200
    assert resposta.get_json()["modelo"] == "SVM"

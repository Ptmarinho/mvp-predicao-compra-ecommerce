# Predição de Compra em E-commerce

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Ptmarinho/mvp-predicao-compra-ecommerce/blob/main/notebook/mvp_predicao_compra.ipynb)
[![Testes do modelo e da API](https://github.com/Ptmarinho/mvp-predicao-compra-ecommerce/actions/workflows/ci.yml/badge.svg)](https://github.com/Ptmarinho/mvp-predicao-compra-ecommerce/actions/workflows/ci.yml)

MVP Acadêmico de Engenharia de Sistemas de Software Inteligentes: um modelo de classificação que estima se uma sessão de navegação vai terminar em compra, servido por uma aplicação full stack.

---

## O problema

Em uma loja online, só **~15% das sessões terminam em compra**. Abordar todos os visitantes com chat ou cupom custa caro e incomoda quem só está olhando. Não abordar ninguém deixa vendas na mesa.

| | |
|---|---|
| **Usuário** | Time de crescimento (growth) da loja |
| **Decisão apoiada** | Acionar ou não uma intervenção (ex.: chat com atendente) durante a sessão |
| **Hipótese** | O comportamento de navegação permite prever, ainda na sessão, quem tem intenção de comprar |
| **Métrica do modelo** | F1-score da classe "comprou" (acurácia engana: "ninguém compra" acerta 84,5%) |
| **Métrica do negócio** | Resultado financeiro das abordagens em relação a abordar todo mundo |

## O que o produto entrega

**Na jornada de compra:** o visitante navega pela loja → o modelo lê o comportamento dele ainda durante a sessão → o time de growth recebe a recomendação de abordar ou não → a abordagem vai só para quem tem chance real de comprar.

- **Encontra os compradores a tempo:** de cada 5 visitantes que vão comprar, o modelo identifica 4 enquanto ainda estão navegando.
- **Gasta a abordagem com quem importa:** de cada 10 sessões que o modelo indica, quase 6 terminam em compra. Sem o modelo, seriam só 1 ou 2.
- **Transforma prejuízo em ganho:** abordar todo mundo daria **prejuízo de R$ 2.780**; abordar só quem o modelo indica rende **≈ R$ 4.800** no mesmo grupo de visitantes (premissas: R$ 5 por abordagem e R$ 25 de margem por comprador abordado).
- **Revela quem sustenta as vendas:** **13% dos visitantes ("compradores decididos") geram mais da metade das compras**. São eles que a loja não pode atrapalhar com pop-ups ou atrito no checkout.
- **Aponta o próximo risco a resolver:** o sinal mais forte de compra é ter passado por páginas valiosas (`PageValues`). Antes de ir para produção, é preciso confirmar que esse dado está disponível durante a sessão.

### Qualidade técnica

Medida em 2.466 sessões que o modelo nunca viu durante o treino:

| Métrica | Valor | O que significa |
|---|---|---|
| Recall | **78%** | Compradores identificados |
| Precisão | 0,57 | Acerto entre as sessões indicadas para abordagem |
| F1-score | **0,66** | Equilíbrio entre os dois acima |
| ROC-AUC | 0,91 | Capacidade de ordenar visitantes por chance de compra |

**Modelo escolhido:** SVM com transformação logarítmica e padronização, após comparar KNN, Árvore de Classificação, Naive Bayes e SVM com validação cruzada.

A análise completa está no [notebook](notebook/mvp_predicao_compra.ipynb), e as escolhas e seus porquês estão no [registro de decisões](docs/decisoes.md).

## Como funciona

```
┌──────────────┐   POST /predicao   ┌────────────────────────┐
│  Front-end   │ ─────────────────▶ │  API Flask             │
│  HTML/CSS/JS │ ◀───────────────── │  valida → modelo .pkl  │
└──────────────┘  classe + probab.  └────────────────────────┘
                                                ▲
                       notebook (Colab) ────────┘ exporta o pipeline treinado
```

1. O **notebook** treina e compara os modelos e exporta o pipeline completo (pré-processamento + SVM).
2. A **API** carrega o modelo uma única vez, valida os dados recebidos e devolve a classe prevista e a probabilidade.
3. O **front-end** coleta os dados da sessão, com exemplos prontos de perfis típicos, e exibe o resultado.
4. O **PyTest** funciona como portão de qualidade: um modelo novo só pode substituir o atual se atender aos requisitos mínimos.

## Como executar

Pré-requisito: Python 3.13 (versão usada no desenvolvimento e no CI).

**1. Instalar as dependências** (uma vez):
```powershell
cd api
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
No Linux ou macOS, use `.venv/bin/python` no lugar de `.\.venv\Scripts\python.exe`.

**2. Subir a API:**
```powershell
.\.venv\Scripts\python.exe app.py
```
A documentação interativa (Swagger) fica em http://127.0.0.1:5000.

**3. Abrir o front-end:** abra o arquivo `front/index.html` no navegador.

## Testes: o portão de qualidade

```powershell
cd api
.\.venv\Scripts\python.exe -m pytest
```

| Requisito | Mínimo | Modelo atual |
|---|---|---|
| F1-score | 0,60 | 0,66 |
| Recall | 0,70 | 0,78 |
| Precisão | 0,50 | 0,57 |
| ROC-AUC | 0,88 | 0,91 |

Os testes também comprovam que um modelo trivial ("ninguém compra") é barrado e que a API rejeita dados inválidos. Para validar um **modelo candidato** antes de substituir o atual:
```powershell
$env:MODELO_PATH = "caminho\do\novo_modelo.pkl"; .\.venv\Scripts\python.exe -m pytest tests/test_modelo.py
```
Os testes rodam automaticamente no GitHub Actions a cada push.

## Segurança e privacidade

- **Dados anonimizados na origem:** região, navegador e sistema operacional são códigos numéricos, e não há identificadores de usuário.
- **Minimização:** o modelo usa só comportamento na sessão; a API recusa campos não previstos (ex.: CPF).
- **Sem persistência:** as entradas enviadas para predição não são gravadas.
- **Integridade do modelo:** só é carregado o `.pkl` versionado no repositório, nunca um arquivo enviado por usuário.

Detalhes na seção 13 do notebook.

## Próximos passos

| Agora | Próximo | Depois |
|---|---|---|
| Ajustar o limiar com custos e margens reais | Teste A/B da intervenção | Usar os perfis de visitante para escolher o tipo de abordagem |
| Validar o `PageValues` em tempo real | Monitoramento de desempenho e *drift* | Testar modelos de conjunto (Random Forest, Gradient Boosting) |

O backlog completo, com histórias de usuário, requisitos não funcionais, tarefas técnicas e critérios de aceite, está em [docs/backlog.md](docs/backlog.md). O andamento de cada item pode ser acompanhado no [quadro do projeto](https://github.com/users/Ptmarinho/projects/1).

## Estrutura do repositório

```
├── data/        dataset original (CSV)
├── notebook/    notebook de criação do modelo (Colab)
├── api/         back-end Flask, modelo exportado e testes PyTest
├── front/       front-end HTML, CSS e JavaScript
└── docs/        registro de decisões e backlog
```

## Dados

**Online Shoppers Purchasing Intention Dataset**: 12.330 sessões, 17 atributos e o alvo `Revenue` (15,5% de compras).

- Fonte: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset)
- Licença: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Autores: Sakar, C. O.; Polat, S. O.; Katircioglu, M.; Kastro, Y. (2018)

# Backlog do produto

Itens do MVP organizados por tipo, cada um com critérios de aceite objetivos.

## Contexto do produto

**O problema da loja:** só ~15% das visitas terminam em compra. O time de growth quer abordar (chat, cupom) quem tem chance real de comprar, sem gastar com quem só está olhando.

**Objetivo do produto:** aumentar a margem por sessão abordada, acionando a intervenção só quando ela compensa.

**Como os itens se conectam à jornada de compra:**

| Momento da jornada | O que o produto entrega | Itens |
|---|---|---|
| O visitante navega pela loja | O comportamento de navegação vira um modelo de intenção de compra | T1, T2 |
| A sessão está acontecendo | O analista vê a chance de compra e se deve abordar | H1 |
| A loja decide se investe na abordagem | O resultado financeiro mostra se o modelo compensa | H2 |
| Antes de o modelo decidir quem é abordado | Só um modelo que atende aos requisitos mínimos vai para produção | R1, R3 |
| Durante todo o processo | Os dados do visitante são protegidos e validados | R2, R4 |

As histórias H3 e H4 atendem ao **avaliador**, que precisa reproduzir e conferir o trabalho.

---

| Tipo | Quando é usado |
|---|---|
| **História de usuário** | Funcionalidade usada por alguém para tomar uma decisão |
| **Requisito não funcional** | Qualidade, segurança e desempenho que o sistema precisa garantir |
| **Tarefa técnica** | Trabalho interno necessário para as entregas acima |

**Status:** ✅ concluído · ⏳ pendente

**Prioridade (MoSCoW):** **Must** = indispensável para o MVP funcionar ou ser aceito · **Should** = importante, mas o MVP funcionaria sem · **Could** = desejável, se houver tempo

**Usuários**
- **Analista de growth:** decide quando acionar uma intervenção (chat, cupom) durante a sessão de um visitante.
- **Avaliador:** precisa reproduzir e avaliar o trabalho do início ao fim.

---

## Definição de Pronto

Vale para **todos** os itens: um item só é considerado concluído quando

1. todos os seus critérios de aceite foram atendidos;
2. os testes automatizados passam no CI;
3. o código está legível, sem imports sobrando e com funções documentadas;
4. o README, o notebook ou o registro de decisões foram atualizados, quando o item muda algo descrito neles;
5. nenhum dado pessoal foi coletado, gravado ou versionado.

---

## Histórias de usuário

### H1. Ver a predição de uma sessão ✅
**Prioridade:** Must · **Evidência:** [front/](../front/index.html), [api/app.py](../api/app.py)  
**Como** analista de growth, **quero** informar os dados de uma sessão e ver a predição, **para** saber se devo acionar a abordagem.
- ✅ O formulário envia os dados para a API e exibe a classe prevista e a probabilidade.
- ✅ Exemplos prontos preenchem o formulário com perfis típicos de visitante.
- ✅ O resultado explica a regra de decisão do modelo (indica compra a partir de ~17% de probabilidade).

### H2. Saber se o modelo compensa financeiramente ✅
**Prioridade:** Should · **Evidência:** [notebook](../notebook/mvp_predicao_compra.ipynb), seção 10  
**Como** analista de growth, **quero** comparar o resultado financeiro do modelo com o de abordar todo mundo, **para** decidir se vale implantar.
- ✅ Matriz de custo e benefício com premissas explícitas.
- ✅ Comparação com as políticas "abordar todos" e "não abordar ninguém".
- ✅ Análise de sensibilidade para margens diferentes.

### H3. Reproduzir o trabalho sem configuração ✅
**Prioridade:** Must · **Evidência:** [notebook](../notebook/mvp_predicao_compra.ipynb), seções 2 e 3; [api/requirements.txt](../api/requirements.txt)  
**Como** avaliador, **quero** executar o notebook sem nenhum ajuste, **para** verificar os resultados por conta própria.
- ✅ O notebook carrega os dados por URL e roda do início ao fim no Colab sem erros.
- ✅ Semente aleatória fixa na divisão dos dados, na validação cruzada e nos modelos.
- ✅ Versões das bibliotecas fixadas iguais às do Colab.

### H4. Avaliar o MVP completo ⏳
**Prioridade:** Must · **Evidência:** [README](../README.md)  
**Como** avaliador, **quero** acessar o notebook, o código, os testes e um vídeo da aplicação em um só lugar, **para** avaliar o trabalho completo.
- ✅ Notebook salvo no GitHub pelo Colab.
- ✅ README explica o problema, os resultados e como executar a aplicação.
- ⏳ Vídeo de até 3 minutos com a aplicação chamando o modelo.
- ⏳ Links testados em janela anônima.

---

## Requisitos não funcionais

### R1. Desempenho mínimo do modelo antes da implantação ✅
**Prioridade:** Must · **Evidência:** [api/tests/test_modelo.py](../api/tests/test_modelo.py), [api/model/avaliacao.py](../api/model/avaliacao.py)  
O modelo só pode ser implantado se atender aos limites mínimos no conjunto de teste congelado.
- ✅ Testes falham se F1 < 0,60, recall < 0,70, precisão < 0,50 ou ROC-AUC < 0,88.
- ✅ Um teste comprova que um modelo trivial ("ninguém compra") é barrado.
- ✅ Um modelo candidato pode ser validado antes da substituição (variável `MODELO_PATH`).

### R2. Validação dos dados recebidos pela API ✅
**Prioridade:** Should · **Evidência:** [api/schemas/sessao.py](../api/schemas/sessao.py), [api/tests/test_api.py](../api/tests/test_api.py)  
A API deve recusar dados malformados ou fora do escopo.
- ✅ Valores fora da faixa retornam erro 422.
- ✅ Campos não previstos (ex.: dados pessoais como CPF) retornam erro 422.

### R3. Testes automáticos a cada alteração ✅
**Prioridade:** Should · **Evidência:** [.github/workflows/ci.yml](../.github/workflows/ci.yml)  
Toda alteração enviada ao GitHub deve ser testada automaticamente.
- ✅ GitHub Actions executa o PyTest a cada push.
- ✅ O selo de status aparece no README.

### R4. Privacidade ✅
**Prioridade:** Should · **Evidência:** [notebook](../notebook/mvp_predicao_compra.ipynb), seção 13; [api/model/loader.py](../api/model/loader.py)  
O sistema deve usar e guardar o mínimo de dados possível.
- ✅ O modelo usa apenas dados de comportamento na sessão, sem identificação do usuário.
- ✅ As entradas enviadas para predição não são gravadas.
- ✅ O back-end só carrega o modelo versionado no repositório.

---

## Tarefas técnicas

### T1. Comparar algoritmos e transformações ✅
**Prioridade:** Must · **Evidência:** [notebook](../notebook/mvp_predicao_compra.ipynb), seções 5 a 9  
- ✅ Holdout estratificado de 80/20.
- ✅ KNN, Árvore de Classificação, Naive Bayes e SVM em pipelines, com validação cruzada estratificada de 5 partições.
- ✅ Normalização, padronização e log + padronização comparadas.
- ✅ Hiperparâmetros otimizados com busca em grade.

### T2. Exportar o modelo com rastreabilidade ✅
**Prioridade:** Must · **Evidência:** [notebook](../notebook/mvp_predicao_compra.ipynb), seção 12; [api/model/metadados_modelo.json](../api/model/metadados_modelo.json)  
- ✅ Pipeline completo (pré-processamento + modelo) exportado em um único arquivo.
- ✅ Versões das bibliotecas, hiperparâmetros e métricas registrados em `metadados_modelo.json`.

### T3. Documentar a API ✅
**Prioridade:** Could · **Evidência:** [api/app.py](../api/app.py)  
- ✅ Swagger disponível na raiz da API.

---

## Depois do MVP (descoberta)

| Item | Motivo |
|---|---|
| Ajustar o limiar com custos e margens reais | Maior pontuação RICE no notebook |
| Validar a disponibilidade do `PageValues` em tempo real | Maior risco identificado: sem ele, o F1 cai de 0,66 para 0,37 |
| Teste A/B da intervenção | Provar que a abordagem aumenta a margem, não só que o modelo acerta |
| Monitoramento de desempenho e *drift* | Os dados cobrem um único ano e uma única loja |
| Usar os perfis de sessão para escolher a intervenção | Ex.: chat para o explorador de conteúdo, nenhuma abordagem para o comprador decidido |

---

## Analogia: priorizar o backlog é como priorizar sessões

O problema que o modelo resolve na loja é o mesmo que um PM resolve no backlog: **recursos limitados e a necessidade de escolher onde investir.**

| Na loja (o modelo) | No backlog (o PM) |
|---|---|
| Os atendentes são limitados | O tempo do time é limitado |
| Abordar só as sessões com chance de compra | Fazer primeiro os itens *Must* |
| Abordar quem não compra custa R$ 5 | Fazer um item de pouco valor custa tempo que faltará para outro |
| Abaixo de 20% de chance, a abordagem não compensa | Itens *Could* só entram se sobrar capacidade |
| O comprador decidido não precisa de abordagem | Item que já funciona bem não precisa de investimento extra |

Em ambos os casos, a decisão certa não é "fazer tudo", e sim **comparar o valor esperado com o custo** e investir onde a conta fecha.

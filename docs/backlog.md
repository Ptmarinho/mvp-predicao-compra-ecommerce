# Backlog do produto

Itens do MVP organizados por tipo, cada um com critérios de aceite objetivos.

| Tipo | Quando é usado |
|---|---|
| **História de usuário** | Funcionalidade usada por alguém para tomar uma decisão |
| **Requisito não funcional** | Qualidade, segurança e desempenho que o sistema precisa garantir |
| **Tarefa técnica** | Trabalho interno necessário para as entregas acima |

**Status:** ✅ concluído · ⏳ pendente

**Usuários**
- **Analista de growth:** decide quando acionar uma intervenção (chat, cupom) durante a sessão de um visitante.
- **Avaliador:** precisa reproduzir e avaliar o trabalho do início ao fim.

---

## Histórias de usuário

### H1. Ver a predição de uma sessão ✅
**Como** analista de growth, **quero** informar os dados de uma sessão e ver a predição, **para** saber se devo acionar a abordagem.
- ✅ O formulário envia os dados para a API e exibe a classe prevista e a probabilidade.
- ✅ Exemplos prontos preenchem o formulário com perfis típicos de visitante.
- ✅ O resultado explica a regra de decisão do modelo (indica compra a partir de ~17% de probabilidade).

### H2. Saber se o modelo compensa financeiramente ✅
**Como** analista de growth, **quero** comparar o resultado financeiro do modelo com o de abordar todo mundo, **para** decidir se vale implantar.
- ✅ Matriz de custo e benefício com premissas explícitas.
- ✅ Comparação com as políticas "abordar todos" e "não abordar ninguém".
- ✅ Análise de sensibilidade para margens diferentes.

### H3. Reproduzir o trabalho sem configuração ✅
**Como** avaliador, **quero** executar o notebook sem nenhum ajuste, **para** verificar os resultados por conta própria.
- ✅ O notebook carrega os dados por URL e roda do início ao fim no Colab sem erros.
- ✅ Semente aleatória fixa na divisão dos dados, na validação cruzada e nos modelos.
- ✅ Versões das bibliotecas fixadas iguais às do Colab.

### H4. Avaliar o MVP completo ⏳
**Como** avaliador, **quero** acessar o notebook, o código, os testes e um vídeo da aplicação em um só lugar, **para** avaliar o trabalho completo.
- ✅ Notebook salvo no GitHub pelo Colab.
- ✅ README explica o problema, os resultados e como executar a aplicação.
- ⏳ Vídeo de até 3 minutos com a aplicação chamando o modelo.
- ⏳ Links testados em janela anônima.

---

## Requisitos não funcionais

### R1. Desempenho mínimo do modelo antes da implantação ✅
O modelo só pode ser implantado se atender aos limites mínimos no conjunto de teste congelado.
- ✅ Testes falham se F1 < 0,60, recall < 0,70, precisão < 0,50 ou ROC-AUC < 0,88.
- ✅ Um teste comprova que um modelo trivial ("ninguém compra") é barrado.
- ✅ Um modelo candidato pode ser validado antes da substituição (variável `MODELO_PATH`).

### R2. Validação dos dados recebidos pela API ✅
A API deve recusar dados malformados ou fora do escopo.
- ✅ Valores fora da faixa retornam erro 422.
- ✅ Campos não previstos (ex.: dados pessoais como CPF) retornam erro 422.

### R3. Testes automáticos a cada alteração ✅
Toda alteração enviada ao GitHub deve ser testada automaticamente.
- ✅ GitHub Actions executa o PyTest a cada push.
- ✅ O selo de status aparece no README.

### R4. Privacidade ✅
O sistema deve usar e guardar o mínimo de dados possível.
- ✅ O modelo usa apenas dados de comportamento na sessão, sem identificação do usuário.
- ✅ As entradas enviadas para predição não são gravadas.
- ✅ O back-end só carrega o modelo versionado no repositório.

---

## Tarefas técnicas

### T1. Comparar algoritmos e transformações ✅
- ✅ Holdout estratificado de 80/20.
- ✅ KNN, Árvore de Classificação, Naive Bayes e SVM em pipelines, com validação cruzada estratificada de 5 partições.
- ✅ Normalização, padronização e log + padronização comparadas.
- ✅ Hiperparâmetros otimizados com busca em grade.

### T2. Exportar o modelo com rastreabilidade ✅
- ✅ Pipeline completo (pré-processamento + modelo) exportado em um único arquivo.
- ✅ Versões das bibliotecas, hiperparâmetros e métricas registrados em `metadados_modelo.json`.

### T3. Documentar a API ✅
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

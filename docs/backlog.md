# Backlog do produto

Histórias de usuário com critérios de aceite, organizadas em marcos. O acompanhamento é feito no quadro do GitHub Projects do repositório.

**Personas**
- **Analista de growth:** decide quando acionar uma intervenção (chat, cupom) durante a sessão.
- **Cientista de dados:** treina e substitui o modelo.
- **Avaliador:** precisa reproduzir o trabalho do início ao fim.

---

## Marco 1: Modelo de classificação

### H1. Carregar os dados sem configuração
**Como** avaliador, **quero** que o notebook carregue os dados por URL, **para** executá-lo no Colab sem nenhum ajuste.
- [x] O CSV está publicado no repositório e é lido pela URL raw.
- [x] O notebook roda do início ao fim no Colab sem erros.

### H2. Comparar algoritmos e transformações
**Como** cientista de dados, **quero** comparar KNN, Árvore, Naive Bayes e SVM com diferentes transformações, **para** escolher o melhor modelo com base em evidência.
- [x] Holdout estratificado de 80/20 com semente fixa.
- [x] Validação cruzada estratificada de 5 partições em pipelines.
- [x] Normalização, padronização e log + padronização comparadas.
- [x] Hiperparâmetros otimizados com busca em grade.

### H3. Traduzir o modelo em resultado de negócio
**Como** analista de growth, **quero** saber quanto o modelo gera em relação a abordar todo mundo, **para** decidir se vale implantar.
- [x] Matriz de custo e benefício com premissas explícitas.
- [x] Comparação com as políticas "abordar todos" e "não abordar ninguém".
- [x] Análise de sensibilidade para margens diferentes.

### H4. Exportar o modelo com rastreabilidade
**Como** cientista de dados, **quero** exportar o pipeline completo com metadados, **para** servir o modelo e saber exatamente qual versão está em uso.
- [x] Pipeline (pré-processamento + modelo) exportado em um único arquivo.
- [x] Versões das bibliotecas, hiperparâmetros e métricas registrados.

---

## Marco 2: Aplicação full stack

### H5. Obter a predição para uma sessão
**Como** analista de growth, **quero** informar os dados de uma sessão e ver a predição, **para** saber se devo acionar a abordagem.
- [x] O formulário envia os dados para a API e exibe a classe prevista e a probabilidade.
- [x] Exemplos prontos preenchem o formulário com perfis típicos.
- [x] A regra de decisão do modelo é explicada no resultado.

### H6. Rejeitar dados inválidos
**Como** responsável pela API, **quero** que dados malformados sejam recusados, **para** evitar predições sem sentido e entradas indevidas.
- [x] Valores fora da faixa retornam erro 422.
- [x] Campos desconhecidos (ex.: dados pessoais) retornam erro 422.

### H7. Documentar a API
**Como** desenvolvedor, **quero** uma documentação interativa, **para** testar a API sem precisar do front-end.
- [x] Swagger disponível na raiz da API.

---

## Marco 3: Qualidade e entrega

### H8. Barrar modelos abaixo do desempenho mínimo
**Como** cientista de dados, **quero** um teste automatizado com limites de desempenho, **para** impedir a implantação de um modelo pior.
- [x] Testes falham se F1 < 0,60, recall < 0,70, precisão < 0,50 ou ROC-AUC < 0,88.
- [x] Um teste comprova que um modelo trivial é barrado.
- [x] Um modelo candidato pode ser validado antes da substituição (variável `MODELO_PATH`).

### H9. Rodar os testes a cada alteração
**Como** time, **queremos** que os testes rodem automaticamente no GitHub, **para** saber na hora se uma mudança quebrou algo.
- [x] GitHub Actions executa o PyTest a cada push.
- [x] O selo de status aparece no README.

### H10. Entregar o MVP
**Como** avaliador, **quero** um vídeo curto e um repositório organizado, **para** avaliar o trabalho completo.
- [ ] Vídeo de até 3 minutos com a aplicação chamando o modelo.
- [ ] Notebook salvo no GitHub pelo Colab.
- [ ] Links testados em janela anônima.

---

## Depois do MVP (descoberta)

| Item | Motivo |
|---|---|
| Ajustar o limiar com custos e margens reais | Maior pontuação RICE no notebook |
| Validar a disponibilidade do `PageValues` em tempo real | Maior risco identificado: sem ele, o F1 cai de 0,66 para 0,37 |
| Teste A/B da intervenção | Provar que a abordagem aumenta a margem, não só que o modelo acerta |
| Monitoramento de desempenho e *drift* | Os dados cobrem um único ano e uma única loja |
| Usar os perfis de sessão para escolher a intervenção | Ex.: chat para o explorador de conteúdo, nenhuma abordagem para o comprador decidido |

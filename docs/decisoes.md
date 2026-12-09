# Registro de decisões

Cada decisão relevante do projeto, no formato **contexto → decisão → alternativas consideradas → consequências**. O objetivo é que qualquer pessoa entenda *por que* o projeto é como é, não só *o que* foi feito.

---

## D1. Dataset: Online Shoppers Purchasing Intention (UCI)

- **Contexto:** o MVP exige um problema de classificação com dataset diferente dos usados na disciplina, carregado por URL.
- **Decisão:** usar o dataset de intenção de compra em e-commerce da UCI (12.330 sessões, licença CC BY 4.0).
- **Alternativas:** churn bancário (tema muito comum em portfólios, licença menos clara), risco de crédito German Credit (só 1.000 linhas, métricas instáveis), predição de defeitos de software (menos apelo de negócio).
- **Consequências:** o problema fala a linguagem de produto (funil, conversão, intervenção). As classes são desbalanceadas (15,5% de compras), o que obriga a escolher bem a métrica. O volume permite treinar SVM em segundos.

## D2. Métrica principal: F1 da classe "comprou"

- **Contexto:** um modelo que sempre responde "não compra" acerta 84,5% das sessões.
- **Decisão:** otimizar e comparar modelos pelo **F1-score**, acompanhando também recall, precisão e ROC-AUC.
- **Alternativas:** acurácia (enganosa com classes desbalanceadas); recall puro (levaria a abordar quase todo mundo).
- **Consequências:** o modelo escolhido equilibra não desperdiçar abordagens e não perder compradores.

## D3. Transformação logarítmica além de normalização e padronização

- **Contexto:** tempos e quantidades de páginas são muito assimétricos (ex.: tempo em produto vai de 0 a 63.973 s).
- **Decisão:** testar, junto com normalização e padronização, a transformação **log(1 + x) seguida de padronização**.
- **Alternativas:** apenas as duas transformações vistas na disciplina; remover *outliers*.
- **Consequências:** o F1 do KNN subiu de 0,48 para 0,61 e o do SVM de 0,59 para 0,65. Nenhuma sessão real precisou ser descartada.

## D4. Modelo escolhido: SVM, e não a Árvore de Classificação

- **Contexto:** SVM (F1 0,674 na validação cruzada) e Árvore (0,649) ficaram próximos.
- **Decisão:** usar o **SVM** (kernel RBF, C = 0,5, gamma = 0,01, `class_weight="balanced"`).
- **Alternativas:** a Árvore tem precisão maior (0,73 contra 0,57) e regras legíveis, mas captura só 59% dos compradores, contra 78% do SVM.
- **Consequências:** com as premissas de negócio (um comprador abordado vale 4 vezes o custo de uma abordagem desperdiçada), recall pesa mais. Se a prioridade passasse a ser explicar cada decisão para o negócio, a Árvore seria a alternativa.

## D5. Limites do teste automatizado (portão de qualidade)

- **Contexto:** o MVP exige um teste PyTest que impeça a implantação de um modelo abaixo do desempenho esperado.
- **Decisão:** exigir, no conjunto de teste congelado, **F1 ≥ 0,60**, **recall ≥ 0,70**, **precisão ≥ 0,50** e **ROC-AUC ≥ 0,88**.
- **Justificativa de cada limite:**
  - *Recall ≥ 0,70:* capturar a maioria dos compradores, que são o que gera receita.
  - *Precisão ≥ 0,50:* no máximo uma abordagem desperdiçada para cada acerto.
  - *F1 ≥ 0,60:* garantir o equilíbrio entre os dois.
  - *ROC-AUC ≥ 0,88:* boa capacidade de ordenar sessões por chance de compra, necessária para ajustar o limiar no futuro.
- **Consequências:** o modelo atual passa com folga (0,66 / 0,78 / 0,57 / 0,91). Um modelo que sempre responde "não compra" é barrado em todos os critérios, e há um teste que comprova isso.

## D6. Modelo exportado treinado apenas com o conjunto de treino

- **Contexto:** era possível retreinar com todos os dados antes de exportar.
- **Decisão:** exportar o modelo treinado **só com o treino**.
- **Consequências:** o conjunto de teste continua sendo dado nunca visto pelo modelo e serve como critério honesto no PyTest. Abrimos mão de ~20% de dados de treino em troca de um portão de qualidade confiável.

## D7. Versões das bibliotecas fixadas iguais às do Colab

- **Contexto:** arquivos `.pkl` do scikit-learn podem não carregar em versões diferentes da que os gerou.
- **Decisão:** fixar no `requirements.txt` as mesmas versões do Colab (scikit-learn 1.9.1, pandas 3.1.2, numpy 2.5.5) e registrá-las no `metadados_modelo.json`.
- **Consequências:** o modelo gerado no notebook carrega no back-end sem erros nem avisos.

## D8. Back-end sem banco de dados

- **Contexto:** o enunciado pede que a aplicação *somente* carregue o modelo, receba os dados e exiba a predição.
- **Decisão:** não persistir as entradas.
- **Consequências:** escopo enxuto e alinhado ao enunciado. Também é uma prática de privacidade: dados que não são guardados não podem vazar.

## D9. Regra de decisão exibida na tela

- **Contexto:** com pesos balanceados, o SVM indica "compra" a partir de ~17% de probabilidade, e não de 50%. Sem explicação, a tela mostraria "vai comprar" com 30% de chance.
- **Decisão:** manter a decisão do modelo e explicar a regra no próprio resultado, ligando-a ao negócio: pelas premissas do notebook, abordar compensa acima de 20% (custo de R$ 5 ÷ margem de R$ 25).
- **Alternativas:** forçar o limiar de 50% (perderia compradores e divergiria das métricas validadas pelo teste).
- **Consequências:** a predição da tela é a mesma medida pelo teste automatizado, e o usuário entende por que uma probabilidade de 30% gera uma recomendação de abordagem.

## D10. Cinco perfis de sessão no agrupamento (seção extra)

- **Contexto:** o coeficiente de silhueta é máximo com 3 grupos.
- **Decisão:** usar **5 grupos**.
- **Consequências:** com 5 grupos surge o perfil "Comprador decidido" (13% das sessões, 54% das compras), que com 3 grupos ficava misturado aos demais. Um agrupamento estatisticamente um pouco pior, mas que gera ações de produto diferentes para cada grupo, é mais útil para o negócio.

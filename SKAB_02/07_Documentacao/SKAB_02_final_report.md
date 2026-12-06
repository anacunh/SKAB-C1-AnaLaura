# SKAB_02 — Machine Learning clássico

## Protocolo experimental

- Cenário B do SKAB_V1.
- 20 experimentos de treinamento.
- 7 experimentos de validação.
- 7 experimentos reservados para teste.
- 21.805 observações de treinamento.
- 7.661 observações de validação.
- 7.935 observações reservadas para teste.

## Configurações avaliadas

- 7 configurações de referência.
- 324 configurações nominais de Machine Learning.
- 12 configurações modelo-limiar após otimização.
- 343 configurações consolidadas.
- 341 configurações elegíveis.
- 2 configurações excluídas por não convergência.

## Melhores resultados de validação

| Etapa | F1 |
|---|---:|
| Referência | 0.772664 |
| Machine Learning clássico | 0.901636 |
| Machine Learning otimizado | 0.897609 |

## Melhor candidato clássico

- Modelo: ML_GAP02_FE09_PP01_RF_unweighted
- Algoritmo: Random Forest.
- Tratamento temporal: GAP02.
- Engenharia de atributos: FE09.
- Pré-processamento: PP01.
- Preditores: 552.
- F1: 0.901636
- FAR: 0.9023%
- MAR: 16.5295%

## Decisão metodológica

O ganho sobre a melhor referência foi de
12.8972 pontos percentuais.

A otimização apresentou diferença de
-0.4027 pontos percentuais
em relação ao melhor modelo clássico.

O Random Forest da T07 foi preservado como principal
candidato clássico. As alternativas da T08 permanecem
documentadas, sem substituir o melhor resultado.

## Auditoria

- Referências de produtos auditadas: 1437
- Hashes confirmados: 1437
- Referências sem hash verificável: 0
- Produtos ausentes: 0
- Hashes divergentes: 0

A conclusão das tarefas sem registro individual foi
recuperada pelo registro consolidado da T09.

## Limitações

### Generalization

O F1 de treinamento do melhor Random Forest foi igual a 1, indicando possível sobreajuste quando comparado ao F1 de validação.

### Experiment variability

O desempenho agregado não garante desempenho uniforme entre os experimentos independentes.

### Optimization

A otimização não aumentou o melhor F1 global. O melhor modelo anterior foi preservado. Os resultados inferiores permanecem registrados para garantir transparência e reprodutibilidade.

### Validation selection

A comparação de múltiplas configurações na mesma validação pode introduzir viés de seleção.

### Global exploratory analysis

A análise exploratória global anterior incluiu informações dos experimentos reservados. O teste não é absolutamente cego.

### Benchmark comparability

O Cenário B possui particionamento distinto do benchmark original do SKAB. Não cabe afirmar superioridade direta.

### Nominal configurations

As configurações nominais incluem reutilizações de modelos e não constituem réplicas independentes.

### Historical documentation

Tarefas iniciais sem registro individual foram confirmadas pelo registro de progresso da T09. A auditoria criptográfica foi limitada aos produtos com hashes recuperáveis.

### Final evaluation

A seleção é preliminar. O modelo definitivo será definido antes da avaliação em teste.

## Continuidade

Próxima sessão: SKAB_03 — Deep Learning.

Nenhum novo treinamento foi realizado na T10.
Nenhum conjunto de teste foi carregado na T10.
A seleção definitiva permanece pendente.
A publicação da SKAB_02 no GitHub permanece pendente.

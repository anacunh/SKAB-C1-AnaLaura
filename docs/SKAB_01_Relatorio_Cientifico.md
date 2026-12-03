# SKAB_01 — Caracterização dos dados e construção
# do protocolo experimental compartilhado

## Identificação

Sessão: 17/21 do planejamento experimental revisado.
Protocolo: SKAB_V1.
Dataset: Skoltech Anomaly Benchmark.
Commit: b2c0d46c2971dcbfe71e26087b6d231998bb91c2

## Objetivo

Estabelecer um protocolo reproduzível de avaliação
de métodos supervisionados e não supervisionados
para detecção de anomalias em séries multivariadas.

## Caracterização do dataset

- 35 arquivos originais.
- 46.806 observações.
- 34 experimentos rotulados.
- 37.401 observações rotuladas.
- 24.334 observações normais.
- 13.067 observações anômalas.
- 9.405 observações sem rótulos explícitos.
- 8 sensores.
- 3 famílias experimentais: other, valve1 e valve2.

## Auditoria de qualidade

Foram examinados 374.448 valores de sensores.

Não foram identificados valores ausentes, não numéricos
ou infinitos nos sensores originais.

Foram identificados 2.549 intervalos temporais irregulares,
correspondentes a 3.223 amostras estimadas como ausentes
em relação à frequência nominal de um segundo.

As irregularidades temporais deverão ser consideradas
na construção de atributos e janelas.

Nenhuma imputação, remoção automática de outliers
ou alteração dos arquivos originais foi realizada.

## Análise exploratória

Foram gerados 109 produtos exploratórios, incluindo
47 figuras distintas em PNG e SVG, 14 tabelas CSV
e um resumo JSON.

As análises contemplaram distribuição de classes,
comportamento temporal, separabilidade descritiva,
correlações e irregularidades de amostragem.

Os resultados exploratórios globais não devem ser
utilizados para selecionar atributos com base no teste.

## Cenário A

Particionamento cronológico por experimento:

- Treinamento: 13.600 observações.
- Teste: 23.801 observações.
- Primeiras 400 observações destinadas ao treino.

O experimento other/2.csv apresenta 296 observações
anômalas no segmento de treinamento oficial.

Essa particularidade foi preservada.

## Cenário B

Particionamento por experimentos completos:

| Conjunto | Experimentos | Observações | Normais | Anômalas |
|---|---:|---:|---:|---:|
| Treinamento | 20 | 21805 | 14176 | 7629 |
| Validação | 7 | 7661 | 4987 | 2674 |
| Teste | 7 | 7935 | 5171 | 2764 |

Foram avaliados 10.000 candidatos de particionamento,
dos quais 3.188 atenderam às restrições estabelecidas.

A divisão selecionada preserva a representação das
três famílias e apresenta prevalências de anomalias
de 34,99%, 34,90% e 34,83%, respectivamente.

Não existe sobreposição de experimentos entre
treinamento, validação e teste.

## Métricas

Principais: F1 da classe anômala, FAR e MAR.

Complementares: Precision, Recall, Specificity,
F1 macro, MCC, AP, ROC-AUC e matriz de confusão.

Temporais: ADD e NAB, utilizando a implementação
oficial e janela de 60 segundos à direita.

A agregação principal utiliza as contagens
acumuladas da matriz de confusão.

Foram aprovados seis testes de equivalência
e oito testes de proteção.

## Referência de desempenho

F1 = 0,78 no leaderboard proposto do SKAB.

O valor representa uma referência experimental,
não um resultado obtido nesta sessão.

## Limitações metodológicas

1. O cenário B não equivale diretamente ao leaderboard.
2. Os rótulos globais foram examinados na EDA e estratificação.
3. O teste não constitui um holdout completamente cego.
4. Os paradigmas C1 e C2 possuem acessos distintos aos rótulos.
5. Os cenários A e B compartilham observações.
6. A equivalência das métricas não garante equivalência
   integral entre os procedimentos de todos os modelos.
7. O acesso aos rótulos de teste depende de disciplina
   experimental, não de uma barreira física.

## Produtos compartilhados

Pacote: SKAB_V1_SHARED.zip.
Arquivos internos: 72.
SHA-256: 7cb7e6143006dfb814b332d0f965c31efae67a2bce7aca20c9e91f6401bfe4c9.

Foram verificados 35 arquivos originais, 17 produtos
metodológicos e dois arquivos de bloqueio.

## Encerramento

Nenhum modelo foi treinado nesta sessão.
Nenhuma predição em dados reais foi produzida.

Os particionamentos e as métricas estão congelados.

O envio do pacote à participante C2 e a publicação
da documentação no GitHub requerem confirmação.

## Próxima sessão

SKAB_02 — Pré-processamento e desenvolvimento
dos modelos de Machine Learning supervisionado.

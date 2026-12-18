# Case público — Classificação de grupos de material no CATMAT

## Problema e pergunta

É possível sugerir um grupo de material a partir da descrição cadastrada, reservando a decisão final para o especialista? Este experimento independente ilustra como comparar uma regra simples com um classificador de texto e tornar visível o custo de encaminhar casos à revisão.

**Não é o motor do Pascoal Data, não é prova de qualidade cadastral e não usa código proprietário.** O alvo é o grupo registrado no CATMAT, não adequação técnica, duplicidade, segurança ou legitimidade do cadastro.

## Origem e integridade

- [Portal oficial de Dados Abertos de Compras Governamentais](https://www.gov.br/compras/pt-br/cidadao/portal-de-dados-abertos).
- [Catálogo CATMAT/CATSER](https://www.gov.br/compras/pt-br/sistemas/conheca-o-compras/catalogo/catalogo-1).
- Dados efetivamente analisados: [espelho público histórico de ant-rod-silva](https://github.com/ant-rod-silva/catmat_compras_gov_pub/tree/6f5831473e3c52d4434658b4ebd2ab63bac6f758), declarado pelo mantenedor como extraído da API de compras públicas nos dias 1 e 2/10/2018; repositório arquivado.
- A revisão do espelho e os hashes Git dos três CSVs são fixados em `evaluate.py`. A integridade de cada arquivo é verificada antes da leitura. Nenhum CSV de terceiros é redistribuído neste projeto.

| Grupo | Rótulo CATMAT | Itens |
|---|---|---:|
| 31 | Rolamentos e mancais | 477 |
| 43 | Bombas e compressores | 528 |
| 48 | Válvulas | 591 |
| **Total** | | **1.596** |

Há 1.459 registros ativos e 137 inativos na extração histórica. Mantivemos ambos os status para este recorte; não inferimos o estado atual. Existem 1.584 descrições normalizadas únicas, 241 códigos PDM distintos e 239 grupos conectados por PDM ou descrição idêntica.

## Protocolo de avaliação

1. Normalizar a descrição (caixa, diacríticos e pontuação), sem fornecer código, status, classe, grupo ou PDM como features estruturadas.
2. Agrupar registros por PDM e descrição normalizada idêntica (componentes conexos). Separação em cinco folds (`StratifiedGroupKFold`, semente 42); cada item recebe uma predição de um modelo que não o viu no treino. Verificamos ausência de interseção por PDM e por descrição normalizada em cada fold.
3. Comparar classe majoritária no treino, regra de palavras-chave com fallback majoritário e TF-IDF de caracteres (3 a 5) + regressão logística (C=1). O vocabulário e pesos são aprendidos somente no treino. Sem seleção de hiperparâmetros após avaliação.
4. Consolidar métricas nas 1.596 predições out-of-fold. Examinar também o encaminhamento seletivo por três limiares ilustrativos do maior score do modelo.

## Resultado executado

| Modelo | Acurácia | F1 macro |
|---|---:|---:|
| Maioria | 37,03% | 18,02% |
| Palavras-chave | 88,72% | 88,83% |
| TF-IDF + regressão logística | **95,36%** | **95,48%** |

**Matriz de confusão:** linhas reais, colunas previstas.

| Real / Previsto | 31 | 43 | 48 |
|---|---:|---:|---:|
| 31 | 471 | 6 | 0 |
| 43 | 4 | 470 | 54 |
| 48 | 0 | 10 | 581 |

O grupo 43 responde por 58 dos 74 erros (78,4%). O F1 macro por fold variou de 83,65% a 99,49%, revelando heterogeneidade entre PDMs que uma métrica agregada esconde.

| Limiar | Cobertura | Sugestões | Revisão | Acurácia nas sugestões |
|---|---:|---:|---:|---:|
| 0,60 | 89,97% | 1.436 | 160 | 98,89% |
| 0,80 | 63,35% | 1.011 | 585 | 100,00% |
| 0,90 | 30,01% | 479 | 1.117 | 100,00% |

O valor de 100% é observado apenas no subconjunto acima do limiar neste recorte; não é garantia futura. Limiar não calibrado, sem conjunto independente para sua seleção. `READY` aqui significa sugestão de grupo, nunca aprovação técnica.

## Reprodução

Python 3.12; dependências exatas em `requirements.txt`. O código baixa somente os três arquivos de origem em uma pasta local ignorada pelo Git, confere os hashes, avalia e grava JSON.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r case_catmat/requirements.txt
python case_catmat/evaluate.py --download --output case_catmat/results.local.json
```

O relatório versionado [results.json](results.json) foi produzido a partir dos arquivos íntegros com as versões declaradas; compare-o com a execução local. A execução requer acesso ao GitHub público para baixar dados.

## Limitações e próximos passos

- Recorte histórico de três grupos; seleção por conveniência, não amostra representativa de catálogos industriais ou CATMAT atual.
- As descrições cadastradas incluem termos associados aos grupos e nomes PDM (informação lexical legítima no domínio, mas facilita a tarefa). Não há garantia de generalização a descrições livres de ERP.
- Os folds agrupados bloqueiam PDMs e descrições idênticas compartilhadas, não todas as paráfrases ou sinônimos possíveis.
- O grupo oficial é um rótulo cadastral, não uma verdade técnica auditada. O benchmark não mede duplicidade, conformidade normativa ou retorno econômico.
- Reformular com catálogo atual oficial, ampliar famílias, curadoria cega, avaliação temporal e conjunto separado de calibração antes de qualquer piloto operacional.

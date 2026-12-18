# Pascoal Data

**Industrial Master Data Governance — Engineering, Intelligence and Trust**

Pascoal Data is an independent engineering initiative focused on the quality, consistency and traceability of industrial material master data (PDM/BOM).

## The challenge

Industrial catalogs often contain incomplete descriptions, inconsistent technical attributes and potential duplicates. Reliable governance requires more than similarity scores: it requires explicit evidence, reproducible checks and accountable human decisions.

## Our approach

- **Data quality:** structured diagnostics and technical consistency checks.
- **Evidence:** traceable findings and reproducible reports.
- **Governance:** recommendations that support, rather than replace, the material specialist.
- **Engineering:** deterministic validation and automated regression testing.

```mermaid
flowchart LR
    A[Industrial catalog] --> B[Quality diagnostics]
    B --> C[Evidence and recommendations]
    C --> D[Specialist evaluation]
```

## Demonstração pública independente / Independent public demo

A demonstração educacional abaixo ilustra a diferença entre liberar automaticamente um registro por haver descrição e encaminhá-lo para revisão com motivos verificáveis. Não reproduz algoritmos, taxonomias, parâmetros, arquitetura interna nem código do Pascoal Data.

```mermaid
flowchart LR
    A[Exemplo sintético] --> B{Atributos demonstrativos}
    B -->|Faltantes ou inconsistentes| C[Revisão com motivos]
    B -->|Presentes| D[Pronto para análise humana]
    C --> E[Especialista]
    D --> E
```

**Executar com Python 3.11+ (somente biblioteca padrão):**

```bash
python demo/triage.py
python -m unittest discover -s tests -v
```

- [Dados fictícios](demo/materials.csv): oito casos construídos manualmente.
- [Implementação independente](demo/triage.py): regras deliberadamente simples, sem integração com o produto.
- [Testes](tests/test_triage.py): omissão de atributos, ausência de aprovação automática e avaliação comparativa.
- [Caso de portfólio](CASE.md): problema, abordagem, resultado e limites.

[![Demo tests](https://github.com/Jk-Pascoal/pascoal-data-showcase/actions/workflows/ci.yml/badge.svg)](https://github.com/Jk-Pascoal/pascoal-data-showcase/actions/workflows/ci.yml)

## Development status

A structural proof of concept has demonstrated synthetic CSV ingestion, catalog diagnostics, report integrity verification and read-only triage. Operational interfaces and technical sufficiency validation are under development and evaluation.

Industrial-scale performance, production readiness and end-to-end human acceptance are not yet established.

## Public showcase

This repository presents a conceptual overview and a standalone synthetic demonstration. The implementation and internal engineering records are maintained separately. No customer data or proprietary implementation is distributed here.

## Português

Pascoal Data é uma iniciativa de engenharia de dados voltada à governança de materiais industriais, com foco em qualidade cadastral, evidências verificáveis e apoio à decisão do especialista. O projeto está em desenvolvimento e validação; não se apresenta como uma solução industrial certificada.

**Engineering decisions should be supported by evidence, not merely by confidence.**

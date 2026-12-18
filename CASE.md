# Evidência antes da decisão — demonstração pública

## Problema
Uma descrição preenchida não garante suficiência técnica para cadastro de materiais. O falso encaminhamento de itens incompletos ao fluxo de cadastro é um risco de qualidade.

## Abordagem
O exemplo compara um baseline propositalmente ingênuo (descrição presente) com uma regra independente de completude e inconsistências em oito registros fictícios, incluindo válvulas sem classe de pressão.

## Resultados reproduzíveis
| Indicador | Baseline ingênuo | Regra didática |
|---|---:|---:|
| Classificações de triagem que coincidem com o rótulo | 3/8 | 8/8 |
| Registros de revisão encaminhados indevidamente como prontos | 5/5 | 0/5 |

Execute `python demo/triage.py` para gerar a avaliação JSON. Cada decisão traz um identificador e motivos quando há revisão.

## Limites
Rótulos e casos foram construídos para ilustrar as próprias regras: não são teste cego, métrica de generalização nem benchmark do Pascoal Data. Os campos e critérios são didáticos e não representam padrões de cadastro validados, aprovação de engenharia, conformidade normativa ou implantação industrial. Mesmo um resultado pronto depende de especialista. Não há dados de cliente ou código do núcleo privado.

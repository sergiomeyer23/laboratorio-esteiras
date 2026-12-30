# Painel do Laboratório

Atualizado em: 2026-12-29 23:38:59 (Brasília)

As esteiras rodam no GitHub Actions com o FreeAI (beam-contributor, com glyph-cluster de reserva). Ciclos diários às 08h17, 12h17, 16h17 e 20h17 (Brasília).
Uso estimado do Actions em 2026-12: 15 de 1400 minutos reservados.

| Esteira | Situação | Última execução | Resultado | Detalhe | Entregas | Último veredito | Nota | Na fila do juiz |
|---|---|---|---|---|---|---|---|---|
| [Laboratório de Ideias](agentes/laboratorio-ideias/) | ativa | 2026-12-29 21:35:08 | rodada fechada | rodada 020, tema extração de dados de notas fiscais e boletos com IA aberta | 20 | 020 REPROVAR | 3/10 | 0 |
| [Lab Dores BR](agentes/lab-dores-br/) | ativa | 2026-12-29 21:35:45 | sem novidade | pequena construtora obra | 1 | 009 AJUSTAR | 6/10 | 0 |
| [Oficina de IA](agentes/oficina-ia/) | PAUSADA pelo juiz | 2026-12-29 21:35:08 | pausada pelo juiz | aguardando nova diretriz | 14 | O014 REPROVAR | 1/10 | 0 |
| [Árbitro de IA](agentes/arbitro-ia/) | PAUSADA pelo juiz | 2026-12-29 21:35:08 | pausada pelo juiz | aguardando nova diretriz | 13 | L018-O014 REPROVAR | 3/10 | 0 |
| [Universidade IA](agentes/universidade-ia/) | ativa | 2026-12-29 21:35:15 | sem novidade | tema agentes e multiagentes | 10 | 018 REPROVAR | 0/10 | 0 |
| [Observatório](agentes/observatorio/) | ativa | 2026-12-29 21:35:29 | rodada gravada | 018 modelos pequenos e provedores gratuitos | 11 | 018 AJUSTAR | 5/10 | 0 |
| [Garimpo](agentes/garimpo/) | ativa | 2026-12-29 21:35:34 | rodada gravada | 019 agentes e multiagentes | 11 | 019 AJUSTAR | 5/10 | 0 |

## Alertas

- **Oficina de IA pausada** após 4 reprovações seguidas. Para retomar, edite [agentes/oficina-ia/diretriz.md](agentes/oficina-ia/diretriz.md).
- **Árbitro de IA pausada** após 3 reprovações seguidas. Para retomar, edite [agentes/arbitro-ia/diretriz.md](agentes/arbitro-ia/diretriz.md).

## Motivo do último veredito

- **Laboratório de Ideias**: Todas as peças GitHub e a melhor ideia da rodada têm licença não declarada, inviabilizando uso comercial. ([resumo](agentes/laboratorio-ideias/atual.md), [diretriz](agentes/laboratorio-ideias/diretriz.md))
- **Lab Dores BR**: O valor de R$ 120/mês citado para assinatura de planilha não aparece comprovado no trecho extraído da fonte. ([resumo](agentes/lab-dores-br/atual.md), [diretriz](agentes/lab-dores-br/diretriz.md))
- **Oficina de IA**: Produto alvo é Reposição de Estoque, mas propõe validação XML de NF-e sem relação com o produto. ([resumo](agentes/oficina-ia/atual.md), [diretriz](agentes/oficina-ia/diretriz.md))
- **Árbitro de IA**: Declara https://www.nfe.fazenda.gov.br/ como aberta no critério 1, contradizendo a verificação automática; as 6 páginas reabertas não são usadas no duelo. ([resumo](agentes/arbitro-ia/atual.md), [diretriz](agentes/arbitro-ia/diretriz.md))
- **Universidade IA**: Entrega vazia: nenhum artigo científico foi selecionado ou analisado, apenas listadas páginas de pesos de modelos sem avaliação. ([resumo](agentes/universidade-ia/atual.md), [diretriz](agentes/universidade-ia/diretriz.md))
- **Observatório**: Ausência total de evidência de quem paga: não identifica cliente, caso de uso comercial nem alternativa paga. ([resumo](agentes/observatorio/atual.md), [diretriz](agentes/observatorio/diretriz.md))
- **Garimpo**: Sem indicação de quem pagaria ou alternativa paga; pela régua, a entrega não passa de AJUSTAR. ([resumo](agentes/garimpo/atual.md), [diretriz](agentes/garimpo/diretriz.md))

## Juiz

[Placar do juiz](juiz/placar.md) · [Régua](juiz/regras.md) · [Vereditos](juiz/vereditos/)

Fora do ciclo (pausados por decisão aprovada): Estúdio Orgânico, Termômetro, Incubadora.

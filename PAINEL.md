# Painel do Laboratório

Atualizado em: 2026-12-29 19:16:21 (Brasília)

As esteiras rodam no GitHub Actions com o FreeAI (auto/coding:free). Ciclos diários às 08h17, 12h17, 16h17 e 20h17 (Brasília).
Uso estimado do Actions em 2026-12: 12 de 1400 minutos reservados.

| Esteira | Situação | Última execução | Resultado | Detalhe | Entregas | Último veredito | Nota | Na fila do juiz |
|---|---|---|---|---|---|---|---|---|
| [Laboratório de Ideias](agentes/laboratorio-ideias/) | ativa | 2026-12-29 18:51:20 | rodada fechada | rodada 018, tema agentes de IA para automação de tarefas repetitivas | 18 | 018 AJUSTAR | 5/10 | 0 |
| [Lab Dores BR](agentes/lab-dores-br/) | ativa | 2026-12-29 16:58:20 | entrega gravada | oficina mecânica | 1 | 009 AJUSTAR | 6/10 | 0 |
| [Oficina de IA](agentes/oficina-ia/) | PAUSADA pelo juiz | 2026-12-29 18:51:50 | rodada fechada | O014 Reposição de Estoque | 14 | O014 REPROVAR | 1/10 | 0 |
| [Árbitro de IA](agentes/arbitro-ia/) | PAUSADA pelo juiz | 2026-12-29 18:52:02 | duelo julgado | L018-O014: OFICINA | 13 | L018-O014 REPROVAR | 3/10 | 0 |
| [Universidade IA](agentes/universidade-ia/) | ativa | 2026-12-29 18:52:17 | rodada gravada | 017 RAG local barato | 9 | 017 AJUSTAR | 6/10 | 0 |
| [Observatório](agentes/observatorio/) | ativa | 2026-12-29 18:52:20 | sem novidade | tema agentes e multiagentes | 10 | 015 AJUSTAR | 5/10 | 0 |
| [Garimpo](agentes/garimpo/) | ativa | 2026-12-29 18:52:24 | rodada gravada | 017 RAG local barato | 10 | 017 AJUSTAR | 7/10 | 0 |

## Alertas

- **Oficina de IA pausada** após 4 reprovações seguidas. Para retomar, edite [agentes/oficina-ia/diretriz.md](agentes/oficina-ia/diretriz.md).
- **Árbitro de IA pausada** após 3 reprovações seguidas. Para retomar, edite [agentes/arbitro-ia/diretriz.md](agentes/arbitro-ia/diretriz.md).

## Motivo do último veredito

- **Laboratório de Ideias**: Falta evidência real de quem paga e preços de concorrentes no Brasil; o próprio Crítico admite que ninguém paga por BadgerPilot ou openbot-scripts. ([resumo](agentes/laboratorio-ideias/atual.md), [diretriz](agentes/laboratorio-ideias/diretriz.md))
- **Lab Dores BR**: O valor de R$ 120/mês citado para assinatura de planilha não aparece comprovado no trecho extraído da fonte. ([resumo](agentes/lab-dores-br/atual.md), [diretriz](agentes/lab-dores-br/diretriz.md))
- **Oficina de IA**: Produto alvo é Reposição de Estoque, mas propõe validação XML de NF-e sem relação com o produto. ([resumo](agentes/oficina-ia/atual.md), [diretriz](agentes/oficina-ia/diretriz.md))
- **Árbitro de IA**: Declara https://www.nfe.fazenda.gov.br/ como aberta no critério 1, contradizendo a verificação automática; as 6 páginas reabertas não são usadas no duelo. ([resumo](agentes/arbitro-ia/atual.md), [diretriz](agentes/arbitro-ia/diretriz.md))
- **Universidade IA**: Artigo sem título nem autores e desalinhado entre cabeçalho (RAG local barato) e corpo (agentes e multiagentes). ([resumo](agentes/universidade-ia/atual.md), [diretriz](agentes/universidade-ia/diretriz.md))
- **Observatório**: Nenhuma URL das páginas abertas foi citada no corpo do texto; a referência [1] não identifica qual paper sustenta os dados. ([resumo](agentes/observatorio/atual.md), [diretriz](agentes/observatorio/diretriz.md))
- **Garimpo**: Aderente ao refoco de RAG local barato, com repositório pouco visível, licença MIT conferida e URL verificada na rodada. ([resumo](agentes/garimpo/atual.md), [diretriz](agentes/garimpo/diretriz.md))

## Juiz

[Placar do juiz](juiz/placar.md) · [Régua](juiz/regras.md) · [Vereditos](juiz/vereditos/)

Fora do ciclo (pausados por decisão aprovada): Estúdio Orgânico, Termômetro, Incubadora.

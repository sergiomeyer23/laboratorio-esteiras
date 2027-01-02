# Painel do Laboratório

Atualizado em: 2027-01-02 00:33:57 (Brasília)

As esteiras rodam no GitHub Actions com o FreeAI (beam-contributor, com glyph-cluster de reserva). Ciclos diários às 08h17, 12h17, 16h17 e 20h17 (Brasília).
Uso estimado do Actions em 2027-01: 20 de 1400 minutos reservados.

| Esteira | Situação | Última execução | Resultado | Detalhe | Entregas | Último veredito | Nota | Na fila do juiz |
|---|---|---|---|---|---|---|---|---|
| [Laboratório de Ideias](agentes/laboratorio-ideias/) | ativa | 2027-01-02 00:30:59 | rodada fechada | rodada 032, tema chatbot de atendimento com base de conhecimento local | 32 | 031 AJUSTAR | 6/10 | 1 |
| [Lab Dores BR](agentes/lab-dores-br/) | ativa | 2027-01-01 21:45:19 | pulado | FreeAI: validação falhou em quem-paga: url fora da lista de fontes abertas permitidas: https://tray.com.br/planos-precos, https://www.lojavirtual.com.br/planos | 7 | 016 AJUSTAR | 6/10 | 0 |
| [Oficina de IA](agentes/oficina-ia/) | ativa | 2027-01-02 00:31:55 | rodada fechada | O028 Ditado Técnico | 28 | O027 AJUSTAR | 5/10 | 1 |
| [Árbitro de IA](agentes/arbitro-ia/) | ativa | 2027-01-02 00:32:18 | duelo julgado | L032-O028: LABORATORIO | 25 | L031-O027 AJUSTAR | 7/10 | 1 |
| [Universidade IA](agentes/universidade-ia/) | ativa | 2027-01-02 00:32:48 | rodada gravada | 033 modelos pequenos e provedores gratuitos | 24 | 032 AJUSTAR | 6/10 | 1 |
| [Observatório](agentes/observatorio/) | ativa | 2027-01-02 00:33:19 | rodada gravada | 032 RAG local barato | 25 | 031 APROVADO | 7/10 | 1 |
| [Garimpo](agentes/garimpo/) | ativa | 2027-01-02 00:33:56 | rodada gravada | 033 modelos pequenos e provedores gratuitos | 25 | 032 APROVADO | 8/10 | 1 |

## Motivo do último veredito

- **Laboratório de Ideias**: A peça marieai/marie-ai usa arquitetura agentic com DAGs e LLM/VLLM, contradizendo a proposta de rodar em computador comum sem API paga. ([resumo](agentes/laboratorio-ideias/atual.md), [diretriz](agentes/laboratorio-ideias/diretriz.md))
- **Lab Dores BR**: Dor ampla demais (lançamentos, conciliação e obrigações acessórias juntos) e extraída de blog promocional, sem relato concreto de tarefa pontual ou lacuna. ([resumo](agentes/lab-dores-br/atual.md), [diretriz](agentes/lab-dores-br/diretriz.md))
- **Oficina de IA**: A biblioteca horstoeko/invoicesuite trata faturas europeias (XRechnung, ZUGFeRD, Factur-X), não NF-e/SEFAZ, invalidando a escolha técnica central. ([resumo](agentes/oficina-ia/atual.md), [diretriz](agentes/oficina-ia/diretriz.md))
- **Árbitro de IA**: Reabriu todas as quatro fontes, conferiu licenças MIT e auditou corretamente a falta de preços publicados e de fontes brasileiras nos dois lados. ([resumo](agentes/arbitro-ia/atual.md), [diretriz](agentes/arbitro-ia/diretriz.md))
- **Universidade IA**: Artigo inédito de fonte aberta com métricas numéricas verificadas, mas foca RAG clínico sem abordar execução local ou baixo custo. ([resumo](agentes/universidade-ia/atual.md), [diretriz](agentes/universidade-ia/diretriz.md))
- **Observatório**: Aderente ao refoco de agentes e multiagentes, sem repetição, com licença MIT conferida na API do GitHub e próximo passo verificável. ([resumo](agentes/observatorio/atual.md), [diretriz](agentes/observatorio/diretriz.md))
- **Garimpo**: Aderente ao refoco em RAG local barato, com repositório público pouco visível, licença MIT conferida e ambas as URLs verificadas na rodada. ([resumo](agentes/garimpo/atual.md), [diretriz](agentes/garimpo/diretriz.md))

## Juiz

[Placar do juiz](juiz/placar.md) · [Régua](juiz/regras.md) · [Vereditos](juiz/vereditos/)

Fora do ciclo (pausados por decisão aprovada): Estúdio Orgânico, Termômetro, Incubadora.

# Oficina de IA

[Voltar ao painel](../../PAINEL.md)

## Missão

Propor uma funcionalidade testável por rodada para um dos 5 produtos: Caixa Fácil MEI, Validador Fiscal NF-e/NFS-e, Ditado Técnico, Reposição de Estoque e Mercavel.

## Etapas

1. Triagem pelo código: repositórios com licença e no tema do produto.
2. Problema e funcionalidade proposta.
3. Evidência de gasto e vantagem.
4. Implementação e experimento com métrica, meta e limite.
5. Decisão: recomendar teste, pendente ou descartar.

## Cadência

4 vezes por dia (08h17, 12h17, 16h17 e 20h17), horário de Brasília.

Situação: ativa. Última execução: 2026-12-31 21:28:34, rodada fechada (O023 Ditado Técnico).

## Régua aplicada pelo juiz

Aderência ao tema, fontes reais abertas na rodada, aplicabilidade ao Brasil por uma pessoa sozinha, licença conferida, evidência de quem paga, achado concreto e sem repetição. Além disso: ligação a um dos 5 produtos e experimento com métrica, meta e limite de reprovação.

Texto completo em [juiz/regras.md](../../juiz/regras.md).

## Onde ler

- [atual.md](atual.md): resumo atual
- [diretriz.md](diretriz.md): diretriz vigente do juiz
- [rodadas/](rodadas/): 23 entrega(s)
- [vistas.md](vistas.md): funcionalidades já propostas
- [resumos/](resumos/): histórico de resumos

## Últimos vereditos do juiz

| Quando | Entrega | Veredito | Nota | Motivo principal |
|---|---|---|---|---|
| 2026-12-31 18:57:57 | [O022](../../juiz/vereditos/oficina-O022-20261231T185757.md) | AJUSTAR | 6 | DANFE no Brasil raramente usa PDF/A-3 com XML embutido; jasy foca padrões europeus ZUGFeRD/XRechnung, criando desencaixe com o contexto brasileiro. |
| 2026-12-31 15:58:24 | [O021](../../juiz/vereditos/oficina-O021-20261231T155824.md) | AJUSTAR | 6 | Contradição central: promete execução local on-device, mas a peça técnica escolhida depende de Google Gemini API paga e Supabase. |
| 2026-12-31 00:58:08 | [O020](../../juiz/vereditos/oficina-O020-20261231T005808.md) | AJUSTAR | 6 | A peça técnica checkjebon-js é focada em supermercados estrangeiros e não suporta leitura ou extração de NFC-e brasileira. |
| 2026-12-30 21:59:11 | [O019](../../juiz/vereditos/oficina-O019-20261230T215911.md) | APROVADO | 9 | Funcionalidade única e testável para Reposição de Estoque, com experimento, métrica, meta e limite de reprovação explícitos, sem repetir achados anteriores. |
| 2026-12-30 18:59:23 | [O018](../../juiz/vereditos/oficina-O018-20261230T185923.md) | APROVADO | 8 | Funcionalidade concreta para Ditado Técnico, com licença MIT conferida, execução local viável para uma pessoa e experimento com métrica, meta e limite claros. |

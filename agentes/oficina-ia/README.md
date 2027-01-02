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

Situação: ativa. Última execução: 2027-01-02 00:31:55, rodada fechada (O028 Ditado Técnico).

## Régua aplicada pelo juiz

Aderência ao tema, fontes reais abertas na rodada, aplicabilidade ao Brasil por uma pessoa sozinha, licença conferida, evidência de quem paga, achado concreto e sem repetição. Além disso: ligação a um dos 5 produtos e experimento com métrica, meta e limite de reprovação.

Texto completo em [juiz/regras.md](../../juiz/regras.md).

## Onde ler

- [atual.md](atual.md): resumo atual
- [diretriz.md](diretriz.md): diretriz vigente do juiz
- [rodadas/](rodadas/): 28 entrega(s)
- [vistas.md](vistas.md): funcionalidades já propostas
- [resumos/](resumos/): histórico de resumos

## Últimos vereditos do juiz

| Quando | Entrega | Veredito | Nota | Motivo principal |
|---|---|---|---|---|
| 2027-01-01 21:59:16 | [O027](../../juiz/vereditos/oficina-O027-20270101T215916.md) | AJUSTAR | 5 | A biblioteca horstoeko/invoicesuite trata faturas europeias (XRechnung, ZUGFeRD, Factur-X), não NF-e/SEFAZ, invalidando a escolha técnica central. |
| 2027-01-01 18:58:25 | [O026](../../juiz/vereditos/oficina-O026-20270101T185825.md) | APROVADO | 8 | Funcionalidade inédita para o Caixa Fácil MEI, com licença MIT conferida e fontes abertas com preço real de alternativa paga (R$ 19,90/mês). |
| 2027-01-01 15:58:49 | [O025](../../juiz/vereditos/oficina-O025-20270101T155849.md) | AJUSTAR | 6 | A peça técnica handle-mcp exige contas em lojas dinamarquesas, sem integração ou dados verificados de atacadistas brasileiros. |
| 2027-01-01 00:58:32 | [O024](../../juiz/vereditos/oficina-O024-20270101T005832.md) | APROVADO | 8 | Funcionalidade inédita e bem escopada para Reposição de Estoque, executável localmente por uma pessoa em Python com CSV. |
| 2026-12-31 21:58:18 | [O023](../../juiz/vereditos/oficina-O023-20261231T215818.md) | APROVADO | 8 | Funcionalidade clara para o Ditado Técnico, com execução local, licença MIT conferida e experimento contendo métrica, meta e limite de reprovação. |

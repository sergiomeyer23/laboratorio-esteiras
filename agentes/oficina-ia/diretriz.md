# Diretrizes do juiz · Oficina de IA

Atualizado em: 2027-01-02 00:59:43 (Brasília), após julgar a entrega O028: APROVADO (nota 8/10)
Reprovações seguidas: 0

## Foco da próxima rodada

Propor funcionalidade testável para outro dos 5 produtos da Oficina (ex.: Mercavel, Caixa Fácil MEI ou Reposição de Estoque) com preço publicado em reais e teste em hardware comum.

## O que evitar

Deixar o campo de preço publicado sem valor quando a fonte traz tarifa, depender de concorrente apenas europeu ou exigir GPU dedicada no experimento.

## Pergunta a responder

Qual funcionalidade enxuta para um dos 5 produtos resolve uma dor com alternativa paga em reais no Brasil e pode ser validada localmente em CPU comum?

## Motivos do último veredito

- Funcionalidade testável e bem delimitada para o Ditado Técnico, com experimento claro contendo métrica, meta e limite de reprovação.
- Todas as fontes citadas foram abertas na rodada e a peça técnica amicalhq/amical possui licença MIT conferida.
- Campo 'Preço publicado' ficou como não apurado apesar do preço em euros na fonte, sem evidência de gasto no mercado brasileiro.
- Requisitos de GPU Metal/Vulkan e teste apenas com áudio sintético deixam em aberto o desempenho em PCs comuns de clínicas brasileiras.

A régua do juiz (juiz/regras.md) continua valendo integralmente.

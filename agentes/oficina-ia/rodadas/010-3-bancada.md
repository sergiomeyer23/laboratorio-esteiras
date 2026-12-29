# Rodada O010 · Oficina Bancada

Produto alvo: Mercavel
Gerado em: 2026-12-28 22:45:55 (Brasília)

Feito: Mercavel opera como plataforma B2B de comparação de preços; representantes enviam listas de fornecedores e compradores cruzam demandas com parecer de IA e pré-pedidos agrupados.

Pendente: Validar se a ausência de funcionalidade de custo/presupóstico estimado antes do contato com o representante é o principal obstáculo ao uso, ou se o modelo atual já satisfaz a necessidade de "economia".

Próxima tarefa: Propor funcionalidade testável de custo estimado/presupóstico pré-pedido para o produto Mercavel, encorpar o existente sem criar produto novo.

Sugestão de funcionalidade testável: Orçamento estimado consolidado por IA antes do contato formal.

Entrada sintética: JSON com campos {"orcamento_id": "001", "demanda": "500 unidades tinta", "restricao_preco": "max R$ 45/unidade", "fornecedores_disponiveis": ["FornA", "FornB"]}.

Saída esperada: JSON com {"orcamento_id": "001", "custo_estimado_total": "R$ 21.500", "melhor_fornecedor": "FornB", "comparativo": {"FornA": "R$ 23.000", "FornB": "R$ 21.500"}, "status": "aprovado_limite"}.

Métrica principal: Precisão de custo estimado vs. custo real no pedido final (meta ≥ 85% de erro absoluto médio).

Número que prova sucesso: 90% de acerto na previsão de custo total para lotes de até 10 itens, medido em 50 simulações com preços públicos de materiais de construção.

Resultado que mata a funcionalidade: Desvio superior a 20% entre custo estimado e custo real em mais de 30% dos casos teste, indicando que a IA não consegue modelar margens ou logística de frete com precisão suficiente.

Suposição mais frágil: Que os preços públicos disponíveis nas APIs de materiais de construção refletem os preços efetivos negociados entre representantes e compradores no modelo B2B ativo.


## Páginas abertas nesta rodada
- https://github.com/plocemourasouza/compara-pro
- https://github.com/alissongois-cmd/construsearch

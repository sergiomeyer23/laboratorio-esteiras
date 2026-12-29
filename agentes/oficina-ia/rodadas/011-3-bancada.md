# Rodada O011 · Oficina Bancada

Produto alvo: Caixa Fácil MEI
Gerado em: 2026-12-29 00:46:36 (Brasília)

Funcionalidade proposta: Previsão de risco de ruptura por SKU com 72h de antecedência usando IA leve (regressão logística) sobre histórico de vendas e prazo médio de fornecedor.

Vantagem concreta: O modelo identifica padrões de estacionalidade e sazonalidade que a planilha não visualiza, permitindo pedido antecipado antes do estoque zerar, reduzindo perdas por falta de mercadoria em domínios fiscal/financeiro.

Implementação: Utilizar dados de vendas (quantidade, data) e prazo de fornecedor (dias) como features. Treinar regressão logística com 12 meses de histórico. Classificar risco como "alto" se probabilidade de ruptura > 70% nos próximos 3 dias. A peça técnica aberta é o repositório GitHub [5] (sistema-caixa-python), licença não declarada, que demonstra estrutura de controle de caixa em Python, servindo de base para a lógica de previsão.

Experimento mínimo:
- Entrada: Série histórica sintética de 60 registros (quantidade vendida/dia) + prazo fixo de fornecedor (10 dias).
- Saída: Etiqueta "risco alto" ou "risco baixo" para cada dia futuro simulado.
- Métrica principal: Acurácia na detecção de dias que levarão estoque a < 3 unidades.
- Número de sucesso: 75% de acurácia (acima do limiar 70%).
- Resultado que mata: Se a acurácia ficar abaixo de 65% em testes com histórico real, a funcionalidade não agrega valor sobre a planilha manual.

Suposição frágil: Que o histórico de vendas do MEI tem sufficientemente padrões repetitivos para que um modelo simples tenha poder preditivo útil, sem ruído excessivo de sazonalidade aleatória.

Feito: etapa Bancada da rodada O011
Pendente: conferência
Próxima tarefa: próxima etapa


## Páginas abertas nesta rodada
- https://materiais.asaas.com/planilha-controle-financeiro-para-mei
- https://github.com/GabrielLeandroSilva/consulta-sim
- https://github.com/brunosansou/controle-de-loja
- https://github.com/EDY075/EDY-Enterprise
- https://github.com/Felipesemprerei/sistema-caixa-python

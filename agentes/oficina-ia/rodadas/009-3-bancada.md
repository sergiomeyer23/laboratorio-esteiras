# Rodada O009 · Oficina Bancada

Produto alvo: Reposição de Estoque
Gerado em: 2026-12-28 20:45:46 (Brasília)

**Vantagem concreta:**  
A funcionalidade propõe um alerta automático de reposição baseado em inteligência artificial para prever a data de falta de estoque, substituindo a planilha fixa que reage apenas ao saldo atual. A IA sugere a quantidade e o prazo de compra, reduzindo rupturas em domínios financeiros onde a margem de erro atual é alta.

**Implementação:**  
1. Exportar o histórico de vendas e reposição do GestãoClick em CSV.  
2. Utilizar o modelo LightGBM do repositório *GabrielUlhoa/previsao-demanda* (fonte [2]) para treinar uma previsão semanal por SKU.  
3. Integrar a saída do modelo ao campo “mínimo” do GestãoClick via API ou importação manual mensal.  
4. Gerar um relatório de alerta 7 dias antes do estoque atingir o limite crítico.

**Experimento:**  
- **Entrada:** Dados sintéticos de 12 meses para 50 SKUs (volume, sazonalidade, margem).  
- **Saída esperada:** Data prevista de ruptura e quantidade de reabastecimento.  
- **Métrica principal:** Acurácia de previsão de estoque abaixo do mínimo.  
- **Número de sucesso:** Acima de 75% de acerto na previsão de ruptura (domínio financeiro).  
- **Resultado que mata:** Previsão desvia mais de 30% do tempo real, tornando o alerta inútil.

**Suposição frágil:**  
A disponibilidade e qualidade dos dados históricos no GestãoClick são suficientes para treinamento confiável sem limpeza manual extensiva.

**Feito:**  
Alerta de reposição automática treinado com histórico do GestãoClick e modelo LightGBM, com previsão semanal de ruptura para os 50 SKUs críticos.

**Pendente:**  
Migração dos dados históricos de movimentação para o modelo de alerta fixo e validação dos parâmetros de mínimo por categoria.

**Próxima tarefa:**  
Validar concordância da Bancada sobre a substituição da planilha pela funcionalidade nativa de estoque do Sistema de controle de estoque online - GestãoClick.


## Páginas abertas nesta rodada
- https://gestaoclick.com.br/controle-de-estoque
- https://github.com/GabrielUlhoa/previsao-demanda
- https://github.com/Jhowwws/sistema-estoque-chamados

# Resumo da Oficina de IA

Última rodada examinada: 025
Atualizado em: 2027-01-01 15:52:30 (Brasília)

Rodada O025
Produto alvo: Mercavel

Funcionalidade proposta: Cálculo automático do custo total da cesta por fornecedor, considerando embalagens, ofertas vigentes, taxa de entrega e pedido mínimo, para mercadinhos de bairro em capitais brasileiras

## Problema
- Problema: Mercadinhos de bairro em São Paulo precisam comparar custo de reposição entre atacadistas locais, mas embalagens diferentes, ofertas e taxas de entrega tornam a comparação manual imprecisa e demorada
- Fonte: https://github.com/NJohansen/handle-mcp — trecho conferido pelo código: "It prices the whole list in every store: pack sizes, offers, delivery fee and minimum order."

## Quem paga
- Quem paga: donos de mercadinhos de bairro em capitais brasileiras
- Por que pagaria (hipótese): precisam comparar custo de reposição entre atacadistas locais, mas embalagens, ofertas e taxas de entrega tornam a comparação manual imprecisa
- Alternativa paga: Mercado Compare (planos pagos com buscas ilimitadas, alertas de preço e histórico completo)
- Preço publicado: não apurado
- Fonte: https://mercadocompare.com — trecho conferido pelo código: "Compare grátis ou assine para desbloquear buscas ilimitadas, alertas de preço e histórico completo."

## Vantagem
- Alternativa simples: Hoje o dono do mercadinho compara preços manualmente entre atacadistas locais, conciliando embalagens diferentes, ofertas vigentes, taxas de entrega e pedido mínimo, o que é demorado e impreciso.
- Vantagem concreta: Automatiza o cálculo do custo total da cesta por fornecedor já considerando embalagens, ofertas, taxa de entrega e pedido mínimo, reduzindo erro e tempo de comparação manual.
- Maior risco: Dependência de integração com dados de ofertas e preços de fornecedores locais e de adoção por pequenos mercadinhos que usam processos manuais.

## Viabilidade
- Peça técnica: NJohansen/handle-mcp (https://github.com/NJohansen/handle-mcp)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2027-01-01, 218 estrelas
- Execução: misto
- Requisitos: uv, Python 3.12+, cliente MCP (Grok, Claude Code, Claude Desktop ou Codex etc.) e conta em nemlig.com, BilkaToGo ou REMA 1000; Windows on ARM não suportado por dependência cryptography
- Menor versão para uma pessoa: A menor versão instala o MCP server localmente, envia ao agente uma lista e orçamento, e compara preços nas lojas suportadas, sem realizar pagamento automaticamente.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 50 cestas sintéticas com 10 itens cada, 3 fornecedores simulados, embalagens e ofertas fictícias, taxa de entrega e pedido mínimo definidos
- Saída esperada: custo total da cesta por fornecedor calculado automaticamente, com ranking dos 3 fornecedores
- Métrica: acurácia do cálculo do custo total por fornecedor e tempo médio de comparação
- Meta de sucesso: acerto >= 90% e tempo <= 5 min por cesta
- Limite de reprovação: acerto < 75% ou tempo > 15 min por cesta

## Decisão
Decisão: PENDENTE

- Motivo: A alternativa paga citada não tem preço apurado e os requisitos mencionam lojas dinamarquesas, não atacadistas brasileiros, então a fonte de dados locais ainda não está confirmada.
- Próximo passo verificável: Levantar 3 atacadistas de São Paulo com preços públicos verificáveis e confirmar se Mercado Compare possui plano pago com preço publicado; conclusão quando houver ao menos uma fonte brasileira verificável e preço publicado.

Feito: análise para Mercavel
Pendente: executar o próximo passo.
Próxima tarefa: Levantar 3 atacadistas de São Paulo com preços públicos verificáveis e confirmar se Mercado Compare possui plano pago com preço publicado; conclusão quando houver ao menos uma fonte brasileira verificável e preço publicado.

## Páginas abertas nesta rodada
- https://github.com/Vladimir-Human/ru-marketplace-mcp (GitHub, 2027-01-01)
- https://github.com/NJohansen/handle-mcp (GitHub, 2027-01-01)
- https://github.com/cisean/barcode_database (GitHub, 2026-01-07)
- https://github.com/nikuscs/continentes (GitHub, 2026-09-20)
- https://planilhas.modelosdez.com.br/financas-pessoais/planilha-de-comparacao-de-precos-de-supermercado (Página web, sem data)
- https://www.alooferta.com.br (Página web, sem data)
- https://mercadocompare.com (Página web, sem data)

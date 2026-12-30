# Resumo da Oficina de IA

Última rodada examinada: 015
Atualizado em: 2026-12-29 23:40:37 (Brasília)

Rodada O015
Produto alvo: Mercavel

Funcionalidade proposta: Rastreamento agendado de preços de itens recorrentes por fornecedor, com alerta de variação percentual em relação ao histórico, para pequenos mercadinhos.

## Problema
- Problema: Pequenos mercadinhos de bairro em São Paulo compram de atacadistas por intuição e perdem margem quando o custo de um item sobe silenciosamente, sem monitoramento histórico.
- Fonte: https://github.com/jgalea/grocery-cli — trecho conferido pelo código: "Track prices over time. Run it on a schedule, log what your regular items cost, and watch how prices move."

## Quem paga
- Quem paga: Consumidores que comparam preços em supermercados e querem alertas de queda de preço
- Por que pagaria (hipótese): Para acompanhar produtos que compra e saber quando vale a pena comprar, com histórico e alertas de queda de preço no plano Pro
- Alternativa paga: AíPerto Pro (assinatura mensal com ranking de preços entre lojas, alertas e inflação pessoal)
- Preço publicado: R$ 19,90 /mês (Pro) e R$ 27,90 /mês (Premium)
- Fonte: https://aiperto.com.br — trecho conferido pelo código: "Pro R$ 19,90 /mês Ranking de preços entre lojas, alertas e inflação pessoal."

## Vantagem
- Alternativa simples: Hoje o mercadinho anota preços de atacadista em caderno ou planilha e confia na memória ao recomprar, sem histórico comparável.
- Vantagem concreta: O sistema registra automaticamente o preço unitário de cada item por fornecedor e alerta quando a variação percentual supera o histórico, permitindo renegociar ou trocar de atacadista antes da margem cair.
- Maior risco: O repositório cobre apenas lojas com adaptadores verificados e não inclui supermercados brasileiros, então a adoção depende de construir novos adaptadores locais.

## Viabilidade
- Peça técnica: jgalea/grocery-cli (https://github.com/jgalea/grocery-cli)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-27, 59 estrelas
- Execução: misto
- Requisitos: binário Go único; adaptadores por loja; acesso às APIs/sites dos supermercados suportados; leituras sem conta em várias lojas
- Menor versão para uma pessoa: Compilar o binário Go e rodar consultas agendadas de preços por loja, salvando saída JSON para comparar itens recorrentes.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: Dados sintéticos: 50 itens recorrentes de mercadinho (arroz, óleo, leite, etc.) x 3 fornecedores atacadistas, com histórico de 4 semanas (20 leituras por item/fornecedor) e 1 rodada nova contendo 15 variações injetadas acima de 15% e 20 itens estáveis.
- Saída esperada: Lista de alertas de variação percentual por item e fornecedor, comparando o preço novo ao histórico médio.
- Métrica: Taxa de acerto na detecção de variações acima do threshold de 15% (verdadeiros positivos + verdadeiros negativos sobre o total).
- Meta de sucesso: Acerto >= 90% na detecção de variações superiores a 15%.
- Limite de reprovação: Acerto < 75% reprova a proposta.

## Decisão
Decisão: PENDENTE

- Motivo: A análise descreve funcionalidade para donos de mercadinhos (B2B), mas o campo 'quem_paga' e a alternativa paga (AíPerto Pro) referem-se a consumidores (B2C), gerando desalinhamento de modelo de negócio; além disso, o risco de ausência de adaptadores para supermercados brasileiros compromete a viabilidade sem validação prévia.
- Próximo passo verificável: Validar com pelo menos 5 donos de mercadinho de bairro em São Paulo se pagariam por alerta de variação de preço de fornecedor, e confirmar se existe fonte de dados acessível (site/API de atacadista) para 3 itens de alto giro; critério de conclusão: 3 de 5 confirmam disposição de pagar e 2 de 3 itens têm fonte de preço acessível.

Feito: análise para Mercavel
Pendente: executar o próximo passo.
Próxima tarefa: Validar com pelo menos 5 donos de mercadinho de bairro em São Paulo se pagariam por alerta de variação de preço de fornecedor, e confirmar se existe fonte de dados acessível (site/API de atacadista) para 3 itens de alto giro; critério de conclusão: 3 de 5 confirmam disposição de pagar e 2 de 3 itens têm fonte de preço acessível.

## Páginas abertas nesta rodada
- https://github.com/Vladimir-Human/ru-marketplace-mcp (GitHub, 2026-12-28)
- https://github.com/supermarkt/checkjebon (GitHub, 2026-12-12)
- https://github.com/NJohansen/handle-mcp (GitHub, 2026-12-29)
- https://github.com/jgalea/grocery-cli (GitHub, 2026-12-27)
- https://planilhas.modelosdez.com.br/financas-pessoais/planilha-de-comparacao-de-precos-de-supermercado (Página web, sem data)
- https://aiperto.com.br (Página web, sem data)
- https://thunderbit.com/pt/blog/top-price-comparison-software (Página web, sem data)

# Resumo da Oficina de IA

Última rodada examinada: 020
Atualizado em: 2026-12-31 00:43:23 (Brasília)

Rodada O020
Produto alvo: Mercavel

Funcionalidade proposta: Digitalizar NFC-e de fornecedores locais e normalizar o preço por quilo, litro ou unidade para comparar o custo de reposição entre atacadistas da cidade.

## Problema
- Problema: Donos de mercearia de bairro no interior (ex.: Ribeirão Preto) não conseguem comparar rapidamente onde repor mais barato, porque embalagens e quantidades variam entre fornecedores.
- Fonte: https://github.com/supermarkt/checkjebon — trecho conferido pelo código: "Simply scan your receipt, or enter your shopping list manually and you can instantly compare how much you would spend at each supermarket on the exact same products."

## Quem paga
- Quem paga: Donos de mercearia de bairro no interior, como em Ribeirão Preto, que precisam repor estoque.
- Por que pagaria (hipótese): Porque embalagens e quantidades variam entre atacadistas e a comparação manual consome tempo.
- Alternativa paga: Mercado Compare, com assinatura para buscas ilimitadas, alertas de preço e histórico completo.
- Preço publicado: não apurado
- Fonte: https://mercadocompare.com — trecho conferido pelo código: "Compare grátis ou assine para desbloquear buscas ilimitadas, alertas de preço e histórico completo."

## Vantagem
- Alternativa simples: Donos de mercearia hoje ligam ou visitam atacadistas da cidade, anotando preços em caderno ou planilha e convertendo manualmente embalagens diferentes para comparar custo de reposição.
- Vantagem concreta: Digitalizar e normalizar automaticamente o preço por quilo, litro ou unidade reduz o tempo de comparação entre fornecedores locais e evita erros de conversão manual.
- Maior risco: A adesão pode ser baixa se fornecedores locais não emitirem NFC-e padronizada ou se os donos não escanearem notas regularmente.

## Viabilidade
- Peça técnica: supermarkt/checkjebon (https://github.com/supermarkt/checkjebon)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-12, 263 estrelas
- Execução: depende de serviço externo
- Requisitos: JavaScript e biblioteca checkjebon-js para carregar dados; digitalização de NFC-e não documentada
- Menor versão para uma pessoa: A menor versão carrega preços com checkjebon-js e permite entrada manual da lista para comparar valores por supermercado.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 50 NFC-e sintéticas com 5 produtos cada, de 3 atacadistas, com embalagens em kg, litro e unidade
- Saída esperada: tabela normalizada com preço por unidade de medida base e ranking de fornecedores por item
- Métrica: tempo médio para comparar custo de reposição por item e taxa de acerto da conversão de unidade
- Meta de sucesso: acerto >= 95% das conversões e tempo <= 30 segundos por item
- Limite de reprovação: acerto < 80% das conversões ou tempo > 60 segundos por item

## Decisão
Decisão: PENDENTE

- Motivo: A execução depende de serviço externo de digitalização de NFC-e ainda não documentado, o preço da alternativa paga não foi apurado e existe risco de baixa adesão se fornecedores locais não emitirem notas padronizadas.
- Próximo passo verificável: Testar a extração de dados estruturados de 5 NFC-e reais de atacadistas de Ribeirão Preto usando a biblioteca checkjebon-js ou fonte equivalente, medindo quantas notas retornam item, quantidade e unidade corretamente; se pelo menos 4 de 5 funcionarem, avançar para o experimento com 50 notas sintéticas.

Feito: análise para Mercavel
Pendente: executar o próximo passo.
Próxima tarefa: Testar a extração de dados estruturados de 5 NFC-e reais de atacadistas de Ribeirão Preto usando a biblioteca checkjebon-js ou fonte equivalente, medindo quantas notas retornam item, quantidade e unidade corretamente; se pelo menos 4 de 5 funcionarem, avançar para o experimento com 50 notas sintéticas.

## Páginas abertas nesta rodada
- https://github.com/Vladimir-Human/ru-marketplace-mcp (GitHub, 2026-12-31)
- https://github.com/supermarkt/checkjebon (GitHub, 2026-12-12)
- https://github.com/NJohansen/handle-mcp (GitHub, 2026-12-30)
- https://github.com/cisean/barcode_database (GitHub, 2026-01-07)
- https://planilhas.modelosdez.com.br/financas-pessoais/planilha-de-comparacao-de-precos-de-supermercado (Página web, sem data)
- https://precosonline.com.br/precos-online (Página web, sem data)
- https://mercadocompare.com (Página web, sem data)

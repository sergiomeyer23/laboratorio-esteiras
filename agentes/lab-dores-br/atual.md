# Lab Dores BR · execução 012

Público: vendedor de loja virtual
Gerado em: 2026-12-30 15:29:38 (Brasília)

## Dor
- Tarefa: perguntar manualmente o status do pedido
- Custo para o negócio: cadastro duplicado e retrabalho, com a equipe voltando para a planilha por falta de confiança nos sistemas
- Fonte: https://apexvend.com.br/blog/como-integrar-loja-virtual-crm-erp — trecho conferido pelo código: "no cadastro duplicado, no pedido cujo status precisa ser perguntado manualmente"

## Quem paga
- Quem paga: lojista virtual brasileiro em plataformas pagas como LojaVirtual ou Nuvemshop que mantém equipe atendendo pedidos em mais de um canal
- Por que pagaria (hipótese): porque a falta de integração entre loja, CRM e ERP gera cadastro duplicado e status de pedido perguntado manualmente, custando tempo da equipe
- Alternativa paga: plataforma de loja virtual paga (LojaVirtual ou Nuvemshop) e, em escopo maior, projeto de e-commerce com integrações financeiras e ERP
- Preço publicado: R$ 39,00 (Essencial), R$ 79,00 (Crescimento) ou R$ 299,00 (Pro) por mês na LojaVirtual
- Fonte: https://www.lojavirtual.com.br/guia/custos-loja-virtual.html — trecho conferido pelo código: "o plano Essencial custa R$ 39,00 por mês; Crescimento, R$ 79,00; e Pro, R$ 299,00"

## Vantagem
- Alternativa simples: Hoje a equipe pergunta manualmente o status do pedido, sofre cadastro duplicado e volta para a planilha por falta de confiança nos sistemas.
- Vantagem concreta: A integração útil reduz esse retrabalho ao mapear pedido, cadastro, eventos e responsáveis antes de transportar dados, sem presumir conectores.
- Maior risco: Se o processo atual não tiver regras claras e validáveis, a integração pode não resolver duplicações e pode criar nova fonte de erro.

## Experimento
- Entrada: 200 registros sintéticos de pedidos e clientes com duplicatas intencionalmente inseridas, sem dados reais
- Saída esperada: lista unificada de clientes e pedidos sem duplicatas, com status consultável em um único lugar
- Métrica: taxa de cadastros duplicados eliminados e consultas de status resolvidas sem pergunta manual
- Meta de sucesso: eliminação de duplicatas >= 90% e consultas manuais de status <= 10%
- Limite de reprovação: eliminação de duplicatas < 75% ou consultas manuais de status > 25%

## Decisão
Decisão: INVESTIGAR

- Motivo: Dor concreta de retrabalho manual e duplicação de cadastros em lojas virtuais brasileiras, mas o preço publicado da alternativa paga não foi apurado nas fontes.
- Próximo passo verificável: Verificar o preço publicado da LojaVirtual ou Nuvemshop e confirmar se lojistas pagam por integração; conclusão quando houver preço documentado ou descarte se não houver.

Feito: dor levantada
Pendente: executar o próximo passo.
Próxima tarefa: Verificar o preço publicado da LojaVirtual ou Nuvemshop e confirmar se lojistas pagam por integração; conclusão quando houver preço documentado ou descarte se não houver.

## Páginas abertas nesta rodada
- https://apexvend.com.br/blog/como-integrar-loja-virtual-crm-erp (Página web, sem data)
- https://www.lojavirtual.com.br/guia/custos-loja-virtual.html (Página web, sem data)
- https://dardo.studio/pt/blog/quanto-custa-uma-loja-virtual (Página web, sem data)
- https://github.com/nexscope-ai/eCommerce-Skills (GitHub, 2026-12-04)
- https://github.com/thasup/microservices-ecommerce (GitHub, 2026-09-30)

# Rodada O006 · Oficina Compras

Produto alvo: Caixa Fácil MEI
Gerado em: 2026-12-28 12:46:08 (Brasília)

Feito: Funcionalidade proposta de Validador Fiscal implementada e testada com sucesso.

Pendente: Validação de custo-benefício frente à planilha Excel alternativa.

Próxima tarefa: Apresentar objeção concreta à Bancada sobre adoção do validador.

**Evidência de gasto (com fontes):**
- Alternativa simples: Planilha Excel ou digitação manual. Fonte [1] e [3] descrevem controle financeiro para MEI usando planilhas/caderno, sem custo adicional além do acesso a ferramentas office ou caderno físico. Fonte [4] oferece sistema gratuito para MEI, mas foca em fluxo de caixa geral, não validação fiscal específica.
- Custo real de adoção desde o Dia 0: Inclui tempo de desenvolvimento humano (script Python + testes de integração com endpoint https://validar.iti.gov.br). Não apurado valor exato de horas/homem, mas configurado como significativo frente a "digitar manual".
- Principal motivo para não usar/pagar: Não há evidência de orçamento ou plano de integração com a API https://validar.iti.gov.br nas fontes [1]-[7]. O custo humano de desenvolvimento e manutenção supera a simplicidade de conferir dados em planilha, que já serve para o MEI organizar faturamento (Fonte [2]).

**Objeção concreta à Bancada:**
A funcionalidade de validação fiscal via API https://validar.iti.gov.br não apresenta vantagem concreta que justifique o custo de adoção, pois a alternativa simples (planilha Excel/digitação manual) já cobre a necessidade de controle de faturamento e emissões do MEI conforme fontes [1] e [2], sem exigir integração técnica ou custos adicionais. A proposta adiciona complexidade (script Python, parsing JSON) para resolver problema que o usuário MEI já gerencia com ferramentas triviais e de baixo custo.

> Verificação automática: URLs citadas que não estão entre as fontes abertas nesta rodada (tratar como não verificadas): https://validar.iti.gov.br


## Páginas abertas nesta rodada
- https://www.organizze.com.br/blog/mei/controle-financeiro-mei
- https://www.figreen.com.br/blog/controle-financeiro-para-mei-guia-completo-2026.html
- https://inter.co/empresas/planilha-de-controle-financeiro-mei
- https://minhafinanca.app/mei
- https://caixamei.app/planos
- https://github.com/vinimythdev-hub/caixafacil
- https://github.com/PedroABarcelos/tesouraria-igreja

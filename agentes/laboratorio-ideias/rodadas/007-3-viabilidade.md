# Rodada 007 · Viabilidade

Tema: classificação de documentos em português com modelos abertos
Gerado em: 2026-12-28 08:02:30 (Brasília)

## Conferi o colega

**Nampara AI Librarian**
*   **Viabilidade técnica:** Alta. Peça de base com licença MIT, processamento local-first e classificação estilo CMOS resolve a dor de organização de PDFs sem exigir envio para a nuvem. O GitHub mostra commit recente (2026-12-28) e estrelas 48, indicando manutenção. O risco técnico é baixo, pois o pipeline já existe e foca em limpeza e indexação, não em OCR puro.
*   **Mínima versão vendável:** Sim. Pipeline local pode ser embalado como serviço de classificação e busca para PMEs. Peças prontas (parser, cleaner, indexador) estão no repo nampara-ai/librarian.
*   **Peças prontas com URL e licença:** [nampara-ai/librarian](https://github.com/nampara-ai/librarian) | MIT.
*   **Semanas de trabalho (estimativa):** 6 semanas para uma pessoa (setup, adaptação de classificador para português, teste de busca, empaquetamento).
*   **Custo mensal com 10 clientes (preço publicado):** Não apurado. Fontes não divulgam preço de serviço; modelo Open Source MIT geralmente segue suporte ou hospedagem (AWS/GCP custos variáveis), não taxa de software.
*   **Maior risco técnico:** Dependência de qualidade do texto de entrada (PDFs escaneados de baixa qualidade podem falhar no parser sem pré-processamento OCR adicional).

**Patrick John Document Intelligence MCP**
*   **Viabilidade técnica:** Alta. Servidor modular MCP fornece OCR e classificação via interfaces padrão. Licença MIT permite uso comercial livre. O repo patrick-john02/Document-Intelligence-MCP (2026-12-28, 0 estrelas) foca em fornecer ferramentas para agentes de IA, o que se encaixa na necessidade de digitalizar notas fiscais em sistemas de PDV brasileiros.
*   **Mínima versão vendável:** Sim. Servidor MCP pode ser instalado localmente ou em nuvem privada para processar documentos, oferecendo OCR e metadados. Integração com softwares de PDV existentes é o diferencial.
*   **Peças prontas com URL e licença:** [patrick-john02/Document-Intelligence-MCP](https://github.com/patrick-john02/Document-Intelligence-MCP) | MIT.
*   **Semanas de trabalho (estimativa):** 4 semanas para uma pessoa (deploy do servidor MCP, configuração de OCR local, teste de classificação em documentos brasileiros).
*   **Custo mensal com 10 clientes (preço publicado):** Não apurado. Fonte não informa preço de serviço; licença MIT não inclui taxa de software, custos seriam de infraestrutura (servidor, OCR engines).
*   **Maior risco técnico:** Precisão de OCR em documentos fiscais brasileiros com formatos variados e qualidade de digitalização baixa; modelos OCR inclusos no repo podem exigir ajuste fino para o padrão local.

**Documind AI**
*   **Viabilidade técnica:** Risco elevado. Projeto promete assistente multi-agente com RAG, OCR e extração de dados, mas licença não declarada impede definição de modelo de negócio ou distribuição. O GitHub mostra stack 100% gratuita (LangGraph, LangChain, FastAPI, PostgreSQL, Docker), mas sem licença, não há como garantir uso comercial ou inclusão no portfólio.
*   **Mínima versão vendável:** Não apurado. Falta definição de licença impede empacotamento como produto vendável.
*   **Peças prontas com URL e licença:** Não aplicável. Licença não declarada (GitHub URL: https://github.com/DeepTechJay/documind-ai).
*   **Semanas de trabalho (estimativa):** Não apurado. Desenvolvimento não pode ser estimado sem clareza sobre direitos sobre o código e modelo.
*   **Custo mensal com 10 clientes (preço publicado):** Não apurado. Ausência de licença e documento de preço torna inviável estabelecer modelo de assinatura.
*   **Maior risco técnico:** Inaptidão legal devido à licença não declarada; risco de infração de direitos autorais se usado em ambiente comercial sem autorização do autor.

Discordo da viabilidade de Documind AI neste momento. A licença não declarada não sustenta um modelo de negócio ou recomendação técnica para cliente corporativo, pois elimina a possibilidade de uso comercial seguro e elimina a definição de custo ou suporte.

## Conferi o colega (continuação)

**Nampara AI Librarian**
*   **Status:** Pronto para teste com dataset local. Risco técnico controlado (qualidade da entrada).
*   **Ação:** Testar pipeline com notas fiscais simples offline.

**Patrick John Document Intelligence MCP**
*   **Status:** Pronto para deploy modular. Risco técnico em precisão OCR local.
*   **Ação:** Testar OCR em documentos fiscais brasileiros no servidor MCP.

Feito: testar Nampara AI Librarian com dataset de notas fiscais simples para validar classificação offline e compliance LGPD.
Pendente: testar Patrick John Document Intelligence MCP com dataset local de notas fiscais para validar precisão OCR e classificação.
Próxima tarefa: coletar dataset local de documentos comerciais brasileiros para teste de ajuste fino nos modelos selecionados.


## Páginas abertas nesta rodada
- https://github.com/DeepTechJay/documind-ai (GitHub, 2026-12-28)
- https://github.com/t5kit/hyperdoc-ink-benchmark (GitHub, 2026-12-28)
- https://github.com/nampara-ai/librarian (GitHub, 2026-12-28)
- https://github.com/Tehila-Hoizman/smart-drive (GitHub, 2026-12-28)
- https://github.com/patrick-john02/Document-Intelligence-MCP (GitHub, 2026-12-28)
- https://github.com/afigjabbarli-tech/dedkr-document-management (GitHub, 2026-12-28)
- https://github.com/stefanlojka/aurora (GitHub, 2026-12-28)
- https://github.com/patrick-john02/doc_classifications (GitHub, 2026-12-28)
- https://github.com/fatiherikli/klassify (Hacker News, 2016-03-08)
- https://www.helm-nagel.com/document-classification-computer-vision-and-nlp-combined (Hacker News, 2021-05-07)
- https://arxiv.org/abs/1909.08402 (Hacker News, 2019-10-11)
- https://arxiv.org/abs/2612.39584 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.39176 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.38955 (arXiv, 2026-12-23)
- https://huggingface.co/nutrientdocs/document-classification-v2 (Hugging Face, 2026-12-09)
- https://huggingface.co/nutrientdocs/document-classification-v3 (Hugging Face, 2026-12-09)

# Rodada 028 · Laboratório de Ideias

Tema: extração de dados de notas fiscais e boletos com IA aberta
Gerado em: 2027-01-01 00:49:37 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 27

Proposta: Ferramenta local de extração de dados de NF-e e boletos para oficinas mecânicas autônomas, sem API paga.

## Problema
- Problema: Oficinas mecânicas autônomas recebem dezenas de notas fiscais de peças e boletos de fornecedores por mês e digitam manualmente os dados no sistema de gestão financeira.
- Fonte: https://github.com/sifter-ai/sifter — trecho conferido pelo código: "Open-source document intelligence engine — schema-driven extraction, NL query, MCP server, Python and TypeScript SDKs. Self-hostable under MIT."

## Quem paga
- Quem paga: Oficinas mecânicas autônomas que recebem NF-e e boletos de fornecedores
- Por que pagaria (hipótese): Para eliminar horas de digitação manual e reduzir erro humano no lançamento financeiro
- Alternativa paga: OMNI OCR para Notas Fiscais
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://omnisistema.com/servicos/ocr-notas-fiscais — trecho conferido pelo código: "3h por dia em digitação manual média por colaborador"

## Vantagem
- Alternativa simples: Digitar manualmente os campos de cada NF-e e boleto no sistema de gestão financeira da oficina.
- Vantagem concreta: Extrai campos estruturados de NF-e e boletos em lote com schema inferido, permitindo consultas exatas por agregação em vez de busca por similaridade, sem API paga ao rodar localmente.
- Maior risco: Depende de um LLM API key configurável e MongoDB no self-hosting, o que pode afastar oficinas sem suporte técnico.

## Viabilidade
- Peça técnica: sifter-ai/sifter (https://github.com/sifter-ai/sifter)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-09-17, 55 estrelas
- Execução: misto
- Requisitos: Docker Compose, MongoDB próprio e chave de API de LLM; self-hostable sob MIT
- Menor versão para uma pessoa: A menor versão self-hosted roda o Sifter via Docker Compose com MongoDB próprio e extração schema-driven usando chave de LLM, processando NF-e e boletos em lote.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 20 documentos sintéticos (10 NF-e e 10 boletos) gerados com campos conhecidos (fornecedor, número, data de emissão, valor total, CNPJ), sem dados reais de clientes
- Saída esperada: registro estruturado por documento com os campos extraídos (fornecedor, número, data, valor, CNPJ) e status de extração
- Métrica: taxa de acerto de campos extraídos por documento, comparada ao gabarito (ground truth)
- Meta de sucesso: acerto >= 90% dos campos nos 20 documentos
- Limite de reprovação: acerto < 75% dos campos nos 20 documentos

## Decisão
Decisão: CONSERTAR

- Motivo: O produto depende de chave de API de LLM e MongoDB próprio, o que conflita com a preferência por execução local sem API paga e afasta oficinas mecânicas sem suporte técnico.
- Próximo passo verificável: Simplificar o self-hosting removendo a dependência de MongoDB e testar extração em 20 documentos sintéticos (10 NF-e e 10 boletos) com meta de acerto >= 90% dos campos.

Nota interna: 7/10

IDEIAS:
sifter-ai/sifter | 7 | Oficinas mecânicas autônomas que recebem NF-e e boletos de fornecedores | 2 | Depende de um LLM API key configurável e MongoDB no self-hosting, o que pode afastar oficinas sem suporte técnico.

Feito: análise de sifter-ai/sifter
Pendente: executar o próximo passo.
Próxima tarefa: Simplificar o self-hosting removendo a dependência de MongoDB e testar extração em 20 documentos sintéticos (10 NF-e e 10 boletos) com meta de acerto >= 90% dos campos.

## Páginas abertas nesta rodada
- https://github.com/sifter-ai/sifter (GitHub, 2026-09-17)
- https://github.com/razvandimescu/gopdf (GitHub, 2026-12-18)
- https://github.com/Swih/mistral-mcp (GitHub, 2026-12-11)
- https://github.com/SAP-samples/btp-cap-dox-invoice-validation (GitHub, 2026-06-11)
- https://omnisistema.com/servicos/ocr-notas-fiscais (Página web, sem data)
- https://arkgenesys.com/ia/ocr-e-processamento-documental (Página web, sem data)
- https://ocr.evtit.com (Página web, sem data)

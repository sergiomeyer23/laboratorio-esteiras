# Garimpo · rodada 029

Tema do refoco: RAG local barato
Gerado em: 2027-01-01 00:51:50 (Brasília)

Descoberta: O verbatim-rag implementa RAG extrativo que retorna trechos literais com citações da fonte, reduzindo alucinação e permitindo auditoria; serve para estudar como construir respostas rastreáveis em setores regulados.

## Problema
- Problema: Escritórios de contabilidade e advocacia no Brasil precisam responder perguntas sobre normas da Receita Federal, CVM ou LGPD com citação exata do dispositivo legal, mas chatbots generativos inventam referências; a alternativa paga é DocsBot/Fineguide (SaaS por assinatura).
- Fonte: https://github.com/KRLabsOrg/verbatim-rag — trecho conferido pelo código: "Provenance-first extractive RAG: retrieve documents, select answer-relevant passages, and return source excerpts with citations instead of freely rewriting the evidence."

## Quem paga
- Quem paga: Escritórios de contabilidade e advocacia brasileiros que respondem consultas sobre normas da Receita Federal, CVM ou LGPD
- Por que pagaria (hipótese): Precisam citar o dispositivo legal exato e evitar referências inventadas por chatbots generativos
- Alternativa paga: DocsBot (SaaS de chatbot treinado em documentos)
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://docsbot.ai/pt — trecho conferido pelo código: "Confiado por mais de 3.000 empresas! Casos de uso"

## Vantagem
- Alternativa simples: Hoje a equipe copia e cola trechos de normas manualmente ou usa chatbot generativo que inventa referências legais, sem rastreabilidade ao dispositivo original.
- Vantagem concreta: Retorna trechos literais com citação exata da fonte, reduzindo alucinação e permitindo auditoria, com execução local em CPU via SPLADE e ModelSpanExtractor sem API paga.
- Maior risco: A provenance não garante verdade: retrieval pode ser incompleto, a fonte pode estar errada e o extrator pode escolher passagem irrelevante, além de não haver TLS, autenticação ou tenancy para produção.

## Viabilidade
- Peça técnica: KRLabsOrg/verbatim-rag (https://github.com/KRLabsOrg/verbatim-rag)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-03, 211 estrelas
- Execução: misto
- Requisitos: Docker; Python com dependências openai, pydantic, rapidfuzz, jinja2 e typing_extensions; modelos locais SPLADE e ModelSpanExtractor (ModernBERT) com pesos disponíveis; docling e chonkie para processamento de documentos.
- Menor versão para uma pessoa: A menor versão usa SPLADE para recuperação, ModelSpanExtractor para selecionar spans verbatim e renderização estática, sem chamadas de API generativa, executável em CPU.
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 50 perguntas sintéticas sobre artigos da LGPD (Lei 13.709/2018) e instruções normativas da Receita Federal públicas, com a resposta esperada sendo um span literal do dispositivo.
- Saída esperada: Para cada pergunta, um trecho literal citado com o identificador do artigo ou seção de origem, ou a indicação de ausência de evidência.
- Métrica: Taxa de respostas verbatim com citação correta, ou seja, span exato presente no documento fonte e referência de dispositivo correta.
- Meta de sucesso: Acerto >= 95% nas 50 perguntas e 0% de referências inventadas.
- Limite de reprovação: Acerto < 80% ou qualquer referência inventada invalida a proposta.

## Decisão
Decisão: APTO

- Motivo: Projeto tem métrica objetiva (>=95% de acerto em 50 perguntas, 0% referências inventadas) e execução local sem API paga via SPLADE e ModelSpanExtractor.
- Próximo passo verificável: Montar corpus de 50 perguntas sintéticas sobre artigos da LGPD e instruções normativas da Receita Federal, rodar pipeline completo e registrar taxa de spans verbatim com citação correta.

Feito: rodada 029 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Montar corpus de 50 perguntas sintéticas sobre artigos da LGPD e instruções normativas da Receita Federal, rodar pipeline completo e registrar taxa de spans verbatim com citação correta.

## Páginas abertas nesta rodada
- https://github.com/software-mansion-labs/react-native-rag (GitHub, 2026-11-19)
- https://github.com/amscotti/local-LLM-with-RAG (GitHub, 2026-07-11)
- https://github.com/KRLabsOrg/verbatim-rag (GitHub, 2026-12-03)
- https://github.com/tg-prplx/vellium (GitHub, 2026-12-29)
- https://docsbot.ai/pt (Página web, sem data)
- https://fineguide.ai/pt/knowledge-base (Página web, sem data)
- https://www.jotform.com/pt/ai/agents/chatbot-base-de-conhecimento (Página web, sem data)

# Rodada 025 · Laboratório de Ideias

Tema: RAG local barato para pequenos negócios
Gerado em: 2026-12-30 21:27:49 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 27

Proposta: Chatbot local de RAG para contadores autônomos consultarem PDFs de normas tributárias sem API paga

## Problema
- Problema: Contadores autônomos brasileiros gastam horas buscando informações em PDFs de legislação e manuais da Receita Federal, sem orçamento para sistemas de IA pagos
- Fonte: https://github.com/weiwill88/Local_Pdf_Chat_RAG — trecho conferido pelo código: "A transparent, runnable Python implementation for learning and inspecting RAG"

## Quem paga
- Quem paga: contadores autônomos brasileiros que consultam PDFs de legislação e manuais da Receita Federal
- Por que pagaria (hipótese): eles gastam horas buscando informações em PDFs de legislação e manuais da Receita Federal, sem orçamento para sistemas de IA pagos
- Alternativa paga: serviços de chat com documentos de IA como o 1min.ai
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://1min.ai/pt-BR/ai-document-chat — trecho conferido pelo código: "Envie PDFs ou documentos e converse com a IA para resumir, responder perguntas, extrair insights"

## Vantagem
- Alternativa simples: Hoje o contador autônomo faz busca manual com Ctrl+F e leitura sequencial em PDFs de normas e manuais da Receita Federal, ou recorre a serviços pagos de chat com documentos como o 1min.ai.
- Vantagem concreta: Permite perguntar em linguagem natural sobre os PDFs tributários e obter respostas com trechos recuperados pelo pipeline híbrido FAISS+BM25 com reranking, rodando localmente com Ollama sem depender de API paga.
- Maior risco: O repositório é educacional e não production-ready, exigindo autenticação, persistência, avaliação e controles de segurança antes de uso com dados reais, além do risco de resposta incorreta em temas fiscais sensíveis.

## Viabilidade
- Peça técnica: weiwill88/Local_Pdf_Chat_RAG (https://github.com/weiwill88/Local_Pdf_Chat_RAG)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-30, 964 estrelas
- Execução: misto
- Requisitos: Python, FAISS, BM25, reranking, Gradio UI, FastAPI; backend local via Ollama ou APIs externas SiliconFlow/OpenAI
- Menor versão para uma pessoa: menor versão usa Ollama local para gerar respostas sobre PDFs indexados com FAISS e BM25, exibidos numa interface Gradio
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 5 PDFs públicos da Receita Federal (Instruções Normativas e manuais tributários) + 20 perguntas sintéticas com gabarito extraído dos próprios PDFs
- Saída esperada: resposta em linguagem natural com trechos recuperados pelo pipeline FAISS+BM25+reranking e citação do trecho fonte
- Métrica: acerto da resposta (match com gabarito) e tempo de resposta por pergunta
- Meta de sucesso: acerto >= 80% das 20 perguntas e tempo <= 30 s por pergunta
- Limite de reprovação: acerto < 60% ou tempo > 120 s por pergunta reprova a proposta

## Decisão
Decisão: CONSERTAR

- Motivo: A proposta promete RAG sem API paga, mas a execucao e 'misto' com SiliconFlow/OpenAI, criando inconsistencia; alem disso, respostas incorretas em temas fiscais tem alto risco.
- Próximo passo verificável: Fixar escopo 100% local com Ollama, remover dependencias de APIs externas do plano e rodar experimento piloto com 5 PDFs da Receita Federal e 20 perguntas com gabarito, medindo acerto e tempo.

Nota interna: 7/10

IDEIAS:
weiwill88/Local_Pdf_Chat_RAG | 7 | contadores autônomos brasileiros que consultam PDFs de legislação e manuais da Receita Federal | 3 | O repositório é educacional e não production-ready, exigindo autenticação, persistência, avaliação e controles de segurança antes de uso com dados reais, além do risco de resposta incorreta em temas fiscais sensíveis.

Feito: análise de weiwill88/Local_Pdf_Chat_RAG
Pendente: executar o próximo passo.
Próxima tarefa: Fixar escopo 100% local com Ollama, remover dependencias de APIs externas do plano e rodar experimento piloto com 5 PDFs da Receita Federal e 20 perguntas com gabarito, medindo acerto e tempo.

## Páginas abertas nesta rodada
- https://github.com/Marker-Inc-Korea/AutoRAG (GitHub, 2026-12-30)
- https://github.com/u14app/neo-chat (GitHub, 2026-12-20)
- https://github.com/pguso/rag-from-scratch (GitHub, 2026-03-11)
- https://github.com/weiwill88/Local_Pdf_Chat_RAG (GitHub, 2026-12-30)
- https://autoomatic.app/insights/como-criar-um-chatbot-com-ia-que-responde-so-pelos-seus-docs (Página web, sem data)
- https://cleberbarbosa.com.br/treinar-chatbot-com-documentos (Página web, sem data)
- https://1min.ai/pt-BR/ai-document-chat (Página web, sem data)

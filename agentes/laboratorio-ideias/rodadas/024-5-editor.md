# Rodada 024 · Laboratório de Ideias

Tema: chatbot de atendimento com base de conhecimento local
Gerado em: 2026-12-30 18:23:58 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 30

Proposta: Chatbot de atendimento para clínicas veterinárias brasileiras, respondendo dúvidas frequentes (vacinas, horários, preços) a partir de uma base de conhecimento local, sem mensalidade de SaaS.

## Problema
- Problema: Clínicas veterinárias pequenas recebem dezenas de mensagens repetidas por dia no WhatsApp sobre vacinas, preços e horários, e pagam R$ 297 a R$ 1.399 por mês por chatbots SaaS com implantação cara, algo inviável para uma pessoa sozinha e com pouco capital.
- Fonte: https://github.com/vicharanashala/cp1 — trecho conferido pelo código: "Curio — a knowledge base that improves itself. Curated FAQ + grounded AI chatbot, a quality-gated Q&A forum, and reputation-based governance."

## Quem paga
- Quem paga: Clínicas veterinárias brasileiras pequenas que recebem dezenas de mensagens repetidas por dia no WhatsApp
- Por que pagaria (hipótese): Para automatizar respostas frequentes sobre vacinas, horários e preços sem depender de mensalidade SaaS cara
- Alternativa paga: ChatBanana, chatbot com IA para atendimento via WhatsApp
- Preço publicado: R$ 297 a R$ 897 por mês
- Fonte: https://chatbanana.com.br/precos — trecho conferido pelo código: "A assinatura do ChatBanana custa de R$ 297 a R$ 897 por mês"

## Vantagem
- Alternativa simples: Responder manualmente no WhatsApp copiando textos de uma lista de perguntas frequentes, ou contratar chatbot SaaS com mensalidade e implantação cara.
- Vantagem concreta: Base local com FAQ curada e busca híbrida keyword + semântica, rodando em mock mode offline sem chamadas de IA ao vivo, eliminando mensalidade de SaaS.
- Maior risco: Exige instalar Node.js e MongoDB localmente e, para busca semântica real, configurar chaves de API rotacionadas; adoção pode ser limitada por falta de suporte técnico na clínica.

## Viabilidade
- Peça técnica: vicharanashala/cp1 (https://github.com/vicharanashala/cp1)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-06-04, 13 estrelas
- Execução: misto
- Requisitos: Node.js >= 20 e MongoDB local ou via Docker Compose; chaves de API opcionais para embeddings/IA, com rotação round-robin.
- Menor versão para uma pessoa: A menor versão usa FAQ curada, busca híbrida por palavra-chave e semântica, chatbot RAG e modo mock offline, sobre Node.js e MongoDB local.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 30 perguntas sintéticas típicas de clínica veterinária (vacinas, horários, preços), cada uma com resposta esperada extraída da FAQ curada
- Saída esperada: resposta textual do chatbot contendo a informação correta da FAQ ou indicação de não saber
- Métrica: acurácia de resposta, percentual de perguntas respondidas corretamente sem API paga em modo mock offline
- Meta de sucesso: acurácia >= 85%
- Limite de reprovação: acurácia < 70%

## Decisão
Decisão: CONSERTAR

- Motivo: A análise não informa a licença do código e depende de instalação local, o que afeta viabilidade e conformidade.
- Próximo passo verificável: Verificar a licença do repositório e executar as 30 perguntas em modo mock offline para medir a acurácia.

Nota interna: 8/10

IDEIAS:
vicharanashala/cp1 | 8 | Clínicas veterinárias brasileiras pequenas que recebem dezenas de mensagens repetidas por dia no WhatsApp | 4 | Exige instalar Node.js e MongoDB localmente e, para busca semântica real, configurar chaves de API rotacionadas; adoção pode ser limitada por falta de suporte técnico na clínica.

Feito: análise de vicharanashala/cp1
Pendente: executar o próximo passo.
Próxima tarefa: Verificar a licença do repositório e executar as 30 perguntas em modo mock offline para medir a acurácia.

## Páginas abertas nesta rodada
- https://github.com/ragieai/basechat (GitHub, 2026-05-21)
- https://github.com/Suraj-G-Rao/RL-Based-Cyber-Threat-Detection (GitHub, 2026-05-04)
- https://github.com/AlexLecu/LLMKGraph (GitHub, 2026-12-26)
- https://github.com/vicharanashala/cp1 (GitHub, 2026-06-04)
- https://mundodosbots.com.br/precos (Página web, sem data)
- https://eupresa.ia.br/blog/quanto-custa-chatbot-empresa-2026 (Página web, sem data)
- https://chatbanana.com.br/precos (Página web, sem data)

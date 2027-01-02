# Rodada 032 · Laboratório de Ideias

Tema: chatbot de atendimento com base de conhecimento local
Gerado em: 2027-01-02 00:30:59 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 31

Proposta: Chatbot de atendimento local para corretores de imóveis autônomos responderem dúvidas de clientes com base em contratos, tabelas e regulamentos salvos no computador.

## Problema
- Problema: Corretores autônomos brasileiros atendem muitas perguntas repetitivas por WhatsApp e perdem tempo procurando informações em PDFs e documentos locais.
- Fonte: https://github.com/kostadindev/knowledge-base-builder — trecho conferido pelo código: "No key? It still works — `build()` falls back to raw extraction so you always get a result"

## Quem paga
- Quem paga: corretores de imóveis autônomos brasileiros que atendem clientes por WhatsApp
- Por que pagaria (hipótese): recebem perguntas repetitivas sobre contratos e tabelas e perdem tempo procurando documentos locais, querendo respostas instantâneas
- Alternativa paga: TotalBot, chatbot de WhatsApp com NLU para atendimento automatizado
- Preço publicado: PREMIUM R$ 1.200 00 Mensal (800 conversas únicas, 15 atendentes)
- Fonte: https://totalbot.net/planos-e-precos — trecho conferido pelo código: "PREMIUM R$ 1.200 00 Mensal 800 conversas únicas com janela de 24h cada 15 Atendentes"

## Vantagem
- Alternativa simples: Hoje o corretor busca manualmente em PDFs, tabelas e regulamentos salvos no computador e responde as dúvidas pelo WhatsApp.
- Vantagem concreta: A ferramenta consolida esses arquivos locais em uma base Markdown estruturada para RAG e chatbot, com extração bruta disponível mesmo sem chave de API paga.
- Maior risco: A qualidade depende dos extratores e, se usar sumarização com LLM, de chaves de API externas; o projeto tem apenas 11 estrelas e pode exigir manutenção manual.

## Viabilidade
- Peça técnica: kostadindev/knowledge-base-builder (https://github.com/kostadindev/knowledge-base-builder)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-16, 11 estrelas
- Execução: misto
- Requisitos: Pacote Python instalado via pip; fontes mais pesadas exigem extras opcionais; sumarização com LLM requer GOOGLE_API_KEY, OPENAI_API_KEY ou ANTHROPIC_API_KEY, mas a extração bruta funciona sem chaves.
- Menor versão para uma pessoa: A menor versão instala o pacote core e gera uma base de conhecimento em Markdown a partir de PDFs, DOCX e planilhas locais, usando extração bruta quando não há chave de API de LLM.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 20 perguntas sintéticas sobre 5 documentos públicos locais (contratos, tabelas e regulamentos), com respostas de referência
- Saída esperada: resposta gerada pelo chatbot com trecho fonte citado
- Métrica: acurácia das respostas corretas nas 20 perguntas
- Meta de sucesso: acerto >= 80%
- Limite de reprovação: acerto < 60%

## Decisão
Decisão: SEGUIR

- Motivo: Nicho com dor clara (perguntas repetitivas por WhatsApp e busca manual em PDFs) e alternativa paga cara (TotalBot R$ 1.200/mês), com caminho local viável via extração bruta sem API paga
- Próximo passo verificável: Instalar o pacote core via pip, gerar base Markdown a partir de 5 documentos públicos locais e rodar as 20 perguntas sintéticas medindo acurácia; conclusão quando acerto >= 80% em 2 semanas

Nota interna: 9/10

IDEIAS:
kostadindev/knowledge-base-builder | 9 | corretores de imóveis autônomos brasileiros que atendem clientes por WhatsApp | 2 | A qualidade depende dos extratores e, se usar sumarização com LLM, de chaves de API externas; o projeto tem apenas 11 estrelas e pode exigir manutenção manual.

Feito: análise de kostadindev/knowledge-base-builder
Pendente: executar o próximo passo.
Próxima tarefa: Instalar o pacote core via pip, gerar base Markdown a partir de 5 documentos públicos locais e rodar as 20 perguntas sintéticas medindo acurácia; conclusão quando acerto >= 80% em 2 semanas

## Páginas abertas nesta rodada
- https://github.com/ragieai/basechat (GitHub, 2026-05-21)
- https://github.com/Suraj-G-Rao/RL-Based-Cyber-Threat-Detection (GitHub, 2026-05-04)
- https://github.com/AlexLecu/LLMKGraph (GitHub, 2027-01-01)
- https://github.com/kostadindev/knowledge-base-builder (GitHub, 2026-08-16)
- https://totalbot.net/planos-e-precos (Página web, sem data)
- https://globalbot.com.br/precos-chatbots (Página web, sem data)
- https://www.ibm.com/br-pt/think/topics/ai-customer-service-chatbots (Página web, sem data)

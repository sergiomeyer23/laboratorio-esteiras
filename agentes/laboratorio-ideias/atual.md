# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 016
Atualizado em: 2026-12-29 09:26:43 (Brasília)

## O que aprendemos

Rodadas 013 a 016 mostraram desafios recorrentes: validação de licenças, dependência de APIs externas e viabilidade técnica em contexto brasileiro. Na Rodada 013, foco em transcrição com Whisper Medium Português (nota 5) e InvoiceGuard-AI (nota 4). Na 014, previsão de demanda bloqueada por licenças não declaradas. Na 015, classificação de documentos com lekto (nota 8, MIT) viável para compliance, mas limitado por conhecimento técnico; document-scanner (nota 6) enfrenta custo com chaves de API. Na 016, chatbots codercops (nota 5) e pop-harness (nota 3, AGPL-3.0) enfrentam restrições de modelo local e licenças.

## Melhores ideias até agora

1. Whisper Medium Português: nota 5 | gratuito (código aberto) | desenvolvedores/usuários | não apurado | código aberto, mas requer conhecimento técnico; "barata" depende de quem tiver desenvolvedor disponível
2. lektohq/lekto: nota 8 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno
3. analyticTalesmith/invoice-ocr-llm-finetune: nota 3 | desenvolvedores | não apurado | não apurado | código aberto, mas requer conhecimento técnico; "barata" depende de quem tiver desenvolvedor disponível
4. codercops/chatcops: nota 5 | Pequenas empresas (tipo: comerciantes locais, clínicas, despachantes) | 8 | Dependência de APIs externas (Claude/OpenAI/Gemini) gera custo recorrente e inviabiliza execução 100% local sem pagamentos.
5. valleyswillian-source/pop-harness: nota 3 | PMEs brasileiras que já usam WhatsApp para atendimento | 8 | Licença AGPL-3.0 impõe obrigações de compartilhamento de alterações, limitando a comercialização de versões fechadas sem análise jurídica prévia.

## Becos sem saída

- InvoiceGuard-AI: não apurado se há produto comercial pronto; risco de construir sem demanda validada.
- Whisper Medium Português: modelo "grande" gratuito; "medium" otimiza hardware comum, mas não comprova economia real para usuário final.
- Aditya35335/gridpulse, apoorva-shree/Vyapaar_Intelligence, vaishnavityra712/Global-Ocean-Freight-Demand-Forecasting-Container-Capacity-Optimization: risco legal por licença não declarada bloqueia uso no Brasil.
- document-scanner: dependência de chaves de API externas gera custos recorrentes.
- buildmind-ai: licença não declarada impede uso comercial seguro.
- pop-harness: licença AGPL-3.0 impõe obrigações de compartilhamento de alterações, limitando a comercialização de versões fechadas sem análise jurídica prévia.
- codercops/chatcops: dependência de APIs externas gera custo recorrente e inviabiliza execução 100% local sem pagamentos.

## Erros da equipe

- Não validar licenças declaradas antes de avaliar viabilidade técnica ou comercial.
- Ignorar contexto brasileiro (sotaques regionais, ruídos ambientais, padrões fiscais) em avaliações de modelos de áudio e OCR.
- Subestimar curva de implantação para soluções que exigem conhecimento técnico interno.
- Não documentar passos para execução local sem API paga em projetos de chatbot.

## Para onde ir agora

Testar execução local de chatbots com modelos abertos em computadores comuns; validar licenças MIT/Apache em projetos de previsão de demanda e OCR; ajustar escopo de MVPs para ideias com nota acima de 7; mapear demandas específicas de PMEs brasileiras para transcrição e ditado em português; analisar impacto da AGPL-3.0 em projetos de atendimento via WhatsApp.

## Pistas novas

- https://github.com/ReviveCoding/retail-forecasting-decision-lab
- https://github.com/ReviveCoding/support-capacity-reliability-platform
- https://github.com/ReviveCoding/retail-planning-forecast-reliability
- https://github.com/VoryxalSoftworks/proj (texto cortado na fonte, URL copiada conforme aparece)
- https://github.com/Aditya35335/gridpulse
- https://github.com/ReviveCoding/reliability-aware-heavy-bulky-delivery

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

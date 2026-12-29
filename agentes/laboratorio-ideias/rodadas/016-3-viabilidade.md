# Rodada 016 · Viabilidade

Tema: chatbot de atendimento com base de conhecimento local
Gerado em: 2026-12-29 09:26:13 (Brasília)

## Conferi o colega

As duas bases técnicas selecionadas possuem licenças distintas que afetam o modelo de negócio. O chatcops (MIT) permite uso comercial fechado e integração em widgets, mas depende de provedores de API externos (Claude/OpenAI/Gemini) por padrão, gerando custo recorrente. Já o pop-harness (AGPL-3.0) oferece execução local com WhatsApp e base de conhecimento, mas a licença impõe obrigações de compartilhamento de alterações, o que limita a comercialização de versões fechadas sem análise jurídica prévia. A hipótese de rodar o chatcops com modelo local aberto reduz custos, mas não está comprovado nas fontes se isso funciona plenamente sem APIs pagas.

No mercado brasileiro, pequenas empresas (comércios locais, clínicas, despachantes) buscam atendimento 24h no site com investimento baixo. A dor é alta: necessidade de presença digital constante sem custos de equipe ou assinaturas caras. O chatcops é a única opção que cumpre o requisito "sem API paga" se adaptado para modelo local, mas isso ainda precisa de validação. O pop-harness atende o canal WhatsApp, comum no Brasil, mas a licença AGPL-3.0 é um obstáculo para produtos comerciais fechados. Não há nas fontes preço de licença declarado, apenas o tipo. A LGPD brasileira exige cuidado ao armazenar dados de clientes localmente. O Pix não afeta o widget diretamente, mas facilita cobrança caso haja integração. Para setores regulados, há necessidade de compliance adicional. A existência de solução boa e barata é provável com o chatcops adaptado, mas ainda depende da execução local.

Feito: seleção de 2 repositórios com licença declarada e foco em atendimento com base de conhecimento.
Pendente: validar execução local sem API paga e qualidade em português; analisar impacto da AGPL-3.0.
Próxima tarefa: testar chatcops em computador comum com modelo aberto local e documentar passos para PME brasileira.


## Páginas abertas nesta rodada
- https://github.com/PRASANTH-7-SENTHIL/MCP-Server-Github (GitHub, 2026-12-29)
- https://github.com/vallewillian-source/pop-harness (GitHub, 2026-12-29)
- https://github.com/asmi-bae/Knowledge-Base-Chatbot-with-Vector-DB (GitHub, 2026-12-29)
- https://github.com/sansanhatecode/askdocs (GitHub, 2026-12-29)
- https://github.com/TalalD3/Dini (GitHub, 2026-12-29)
- https://github.com/3DnC3/Ark_Mobile (GitHub, 2026-12-29)
- https://github.com/codercops/chatcops (GitHub, 2026-12-28)
- https://github.com/oberpierre/movie-graph-chatbot (GitHub, 2026-12-28)
- https://arxiv.org/abs/2612.42986 (arXiv, 2026-12-26)
- https://github.com/the-open-agent/openagent (Página web, sem data)
- https://github.com/nlp4se/knowledge_based_chatbot (Página web, sem data)

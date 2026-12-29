# Rodada 019 · Viabilidade

Tema: modelos pequenos rodando em computador comum
Gerado em: 2026-12-29 20:48:08 (Brasília)

## Conferi o colega

Os projetos listados demonstram potencial para execução local, mas apresentam lacunas regulatórias e técnicas para operação no Brasil. O clanker-mind (MIT) oferece execução 100% local em hardware comum (8GB RAM/i5), eliminando custos de API e atendendo o requisito de privacidade para automações simples, sendo a opção mais viável para implantação imediata sem custos recorrentes. O SLM (TimoKruth) sob GPL-3.0 impede uso comercial fechado sem liberação de alterações, limitando seu uso para startups que desejam manter código proprietário. O SLM (wellmanifest) tem licença não declarada, exigindo análise jurídica antes de qualquer uso comercial, embora seu foco em tarefas delimitadas seja útil para prototipagem. Nenhum dos projetos possui preços publicados nas fontes; portanto, custo com 10 clientes só com preço publicado é 'não apurado'. O maior risco técnico para o clanker-mind é a capacidade de treinamento em hardware de 8GB RAM, que pode ser insuficiente para ajustes finos extensivos, embora a inferência seja viável. Para o SLM (TimoKruth), o risco é a complexidade de conformidade com a LGPD ao treinar com dados brasileiros, exigindo anonimização rigorosa. Discordo quando a técnica não sustentar a LGPD sem anonimização adequada, visto que o treinamento em dados pessoais sem consentimento fere a regulamentação brasileira.

Feito: listagem de 3 projetos open-source com foco em execução local e hardware comum.
Pendente: validar licenças e testar execução em configurações de 8GB RAM para confirmar viabilidade prática.
Próxima tarefa: selecionar um problema operacional específico de PME no Brasil para desenvolver o próximo achado, evitando ferramentas genéricas para devs.


## Páginas abertas nesta rodada
- https://github.com/deucebucket/clanker-mind (GitHub, 2026-12-29)
- https://github.com/owahltinez/llm-tutorial (GitHub, 2026-12-29)
- https://github.com/abu4evere/mindlab-brain (GitHub, 2026-12-29)
- https://github.com/TimoKruth/SLM (GitHub, 2026-12-29)
- https://github.com/wellmanifest/slm (GitHub, 2026-12-29)
- https://arxiv.org/abs/2612.45380 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.45377 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.45354 (arXiv, 2026-12-28)
- https://www.8ration.com/blogs/best-open-source-small-language-models (Página web, sem data)

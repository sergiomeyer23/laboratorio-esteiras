# Rodada 019 · Caçador

Tema: modelos pequenos rodando em computador comum
Gerado em: 2026-12-29 20:48:08 (Brasília)

# Caçador do Laboratório de Ideias · Round 019

## 1. clanker-mind
- **O que faz**: Aprende palavras de conversa e responde em suas próprias frases, funcionando como um modelo de linguagem treinado localmente sem dependência de APIs externas.
- **Peça de base**: https://github.com/deucebucket/clanker-mind (MIT)
- **Última atualização**: Não informada
- **Por que serviria no Brasil**: Execução 100% local elimina custos recorrentes de APIs; modelo em Rust roda em hardware comum (8GB RAM/i5), atendendo PMEs que buscam privacidade e economia em automações simples.

## 2. SLM (TimoKruth)
- **O que faz**: Experimentos treinando pequenos modelos de linguagem do zero em datasets de benchmark usando MLX, focando em modelos compactos e eficientes.
- **Peça de base**: https://github.com/TimoKruth/SLM (GPL-3.0)
- **Última atualização**: Não informada
- **Por que serviria no Brasil**: Licença GPL-3.0 impede uso comercial fechado sem liberar alterações; porém, o código de treinamento serve de base para pesquisadores e startups que desejam criar modelos otimizados para hardware brasileiro sem pagar serviços de nuvem.

## 3. SLM (wellmanifest)
- **O que faz**: Define um padrão portátil para tarefas de pequenos modelos de linguagem, com código verificado em slices e evidências de funcionamento.
- **Peça de base**: https://github.com/wellmanifest/slm (licença não declarada)
- **Última atualização**: Não informada
- **Por que serviria no Brasil**: Ausência de licença declarada limita uso comercial seguro; no entanto, o enfoque em "bounded tasks" e código verificável oferece um template para desenvolvimento de produtos focados em funções específicas (como atendimento ao cliente) que podem ser adaptados ao mercado brasileiro com os devidos cuidados jurídicos.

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

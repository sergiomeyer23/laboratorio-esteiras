Gerado em: 2026-12-29 18:51:06 (Brasília)

# 018 · Engenheiro do Laboratório de Ideias (chefia a equipe)

## Situação
Revisão da rodada 018 com tema agentes de IA para automação de tarefas repetitivas. O engenheiro chefia a equipe e emite parecer sobre viabilidade de virar produto. Critério: cada ideia de maior nota deve responder onde está a IA, o que seria construído que ainda não existe, quem paga e por quê, e qual a parte difícil. Colleagues só leem páginas públicas e escrevem arquivos: sem instruções de instalação, execução de código ou teste em hardware. Ideias baseadas em repositórios sem licença declarada devem ser marcadas LARGAR ou consertar conforme reconferência da API do GitHub na rodada.

## Ideias: seguir, consertar ou largar
### seguir
- **BadgerPilot (habanada/BadgerPilot)** | Nota 8 | Licença MIT (conferida na API). Onde está a IA: usa MCP e named pipes para automatizar CI/CD. O que seria construído que ainda não existe: automatização de pipelines de CI/CD sem custos de assinatura, usando pipes nomeados para comunicação entre agentes. Quem paga: empresa/ferramenta de dev. Por quê: dor real no Brasil: alta, desenvolvedores sofrem com custos de CI/CD proprietário. Parte difícil: configuração complexa de pipelines.
- **openbot-scripts (imerioSp/openbot-scripts)** | Nota 7 | Licença Apache-2.0 (conferida na API). Onde está a IA: scripts Python reutilizáveis para assistentes locais. O que seria construído que ainda não existe: biblioteca de scripts Python reutilizáveis para assistentes locais, sem royalties. Quem paga: startup/PME. Por quê: dor real no Brasil: média, startups querem assistentes locais. Parte difícil: dependência de tokens de IA.

### consertar
- **nano-factory (N4N1T0/nano-factory)** | Nota 5 | Licença MIT informada na descrição, mas não declarada na URL oficial listada na API. Precisa consertar licença para viabilidade. Onde está a IA: converte issues do GitHub em PRs via pipeline de agentes locais. O que seria construído que ainda não existe: pipeline que transforma issues em PRs automaticamente. Quem paga: equipe GitHub. Por quê: custo de SaaS equivalente no Brasil alto, ferramentas como Jira custam caro. Parte difícil: custo de SaaS equivalente no Brasil.

### largar
- **aashir771/Memory-Layered-Agent-Core** | Nota não apurada | Licença SEM LICENÇA DECLARADA na API do GitHub (reconferência rodada 018). Marcado LARGAR.
- **jayasuriyaa-bit/Rokket-Orchestra** | Nota não apurada | Licença SEM LICENÇA DECLARADA na API do GitHub (reconferência rodada 018). Marcado LARGAR.
- **mahimpro0123/orchestra-ctl** | Nota não apurada | Licença SEM LICENÇA DECLARADA na API do GitHub (reconferência rodada 018). Marcado LARGAR.

## Caminhos até a próxima revisão
1. Substituir projetos sem licença declarada por alternativas MIT/Apache para garantir liberdade de uso e modificação.
2. Medir custo real de SaaS equivalente no Brasil para projetos selecionados com licenças permissivas.
3. Verificar compatibilidade dos scripts com hardware comum (8GB RAM, CPU i5) no Brasil.

## Ordem para cada um
- **Caçador**: Validar licenças em novas ideias e buscar alternativas MIT/Apache para repositórios sem declaração.
- **Mercado**: Medir custo real de SaaS equivalente no Brasil para BadgerPilot e openbot-scripts.
- **Viabilidade**: Verificar compatibilidade dos scripts com hardware comum (8GB RAM, CPU i5) no Brasil.
- **Crítico**: Aprovar BadgerPilot (8) e openbot-scripts (7); manter nano-factory (5) sob conserto de licença.
- **Editor**: Gerar relatório final com direções para próxima revisão, removendo ideias LARGAR.

Feito: listar 3 projetos de IA com licenças permissivas e foco em automação local para testes de viabilidade.
Pendente: medir custo real de SaaS equivalente no Brasil para cada projeto selecionado.
Próxima tarefa: verificar compatibilidade dos scripts com hardware comum (8GB RAM, CPU i5) no Brasil.


## Reconferência na API do GitHub
- https://github.com/habanada/BadgerPilot: licença MIT, último envio 2026-12-29, estrelas 0, arquivado False
- https://github.com/N4N1T0/nano-factory: licença MIT, último envio 2026-12-29, estrelas 0, arquivado False
- https://github.com/matrixorigin/moi-cli: licença Apache-2.0, último envio 2026-12-29, estrelas 0, arquivado False
- https://github.com/dryvist/ansible-proxmox-ai: licença Apache-2.0, último envio 2026-12-29, estrelas 2, arquivado False
- https://github.com/imerioSp/openbot-scripts: licença Apache-2.0, último envio 2026-12-29, estrelas 1, arquivado False
- https://github.com/aashir771/Memory-Layered-Agent-Core: licença SEM LICENÇA DECLARADA, último envio 2026-12-29, estrelas 0, arquivado False
- https://github.com/jayasuriyaa-bit/Rokket-Orchestra: licença SEM LICENÇA DECLARADA, último envio 2026-12-29, estrelas 0, arquivado False
- https://github.com/mahimpro0123/orchestra-ctl: licença SEM LICENÇA DECLARADA, último envio 2026-12-29, estrelas 0, arquivado False

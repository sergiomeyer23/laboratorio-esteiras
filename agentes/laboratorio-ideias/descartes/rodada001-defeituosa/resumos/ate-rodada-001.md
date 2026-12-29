# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 001
Atualizado em: 2026-12-27 20:05:05 (Brasília)

## O que aprendemos

O Bowerbird (nota 8) demonstra que RAG local é viável em hardware comum graças à otimização de modelos menores, ao contrário do Avenlo (nota 6), que exige configurações mais altas. A discussão sobre requisitos de GPU e memória no Brasil foi resolvida apontando a otimização de modelos como fator chave para a viabilidade em notebooks comuns.

## Melhores ideias até agora

1. Bowerbird | 8 | MIT | usuário | 3 | dependência de modelos não maintenidos - https://github.com/jolovicdev/bowerbird
2. NoteScout RAG | 7 | comunidade | 2 | risco de incompatibilidade com updates de LLM - https://github.com/tosindupeolayebi/NoteScout_RAG
3. Avenlo | 6 | não declarada | usuário | 4 | alto consumo de memória RAM - https://github.com/Hapibit/Avenlo
4. Idea: AI-research-system | 6 | não declarado | não apurado - https://github.com/eduarduque/ai-research-system
5. Idea: Lore | 5 | não declarado | não apurado - https://github.com/Panolix/Lore

## Becos sem saída

O Avenlo apresenta alto consumo de memória RAM como maior risco, tornando-o inviável para PCs comuns no Brasil sem upgrades significativos. A dependência de modelos não maintenidos do Bowerbird também representa risco de longo prazo.

## Erros da equipe

Não validar previamente os requisitos de hardware dos projetos contra a realidade do mercado de PCs brasileiros. Descartar a viabilidade baseada em suposições sem teste em hardware local.

## Para onde ir agora

Descrever como cada projeto resolve um problema específico de um tipo de negócio local, focando nas necessidades de consultoria e compliance regulatório sem dependência de nuvem.

## Pistas novas

1. Testar execução do Bowerbird em notebooks com GPU integrada Intel/AMD comum no Brasil para validar desempenho real.
2. Verificar compatibilidade do NoteScout RAG com a última versão do LlamaCPP após updates recentes de modelo.
3. Avaliar se a arquitetura LiteLLM pode ser usada como ponte para reduzir risco de incompatibilidade no NoteScout RAG.
4. Mapear demanda de pequenos negócios brasileiros por assistentes de documentos locais para priorizar features.
5. Testar modelo Qwen2.5 local como alternativa de baixo custo para reduzir requisitos de memória do Avenlo.
6. Revisar licenças MIT e comunitárias para garantir sustentabilidade do Bowerbird e NoteScout RAG a longo prazo.

Feito: listar três projetos abertos viáveis para produtos RAG local com baixo custo.
Pendente: validar requisitos de hardware dos projetos contra PCs comuns no mercado brasileiro.
Próxima tarefa: descrever como cada projeto resolve um problema específico de um tipo de negócio local.

# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 012
Atualizado em: 2026-12-28 22:02:38 (Brasília)

## O que aprendemos
As rodadas 001 a 012 revelaram padrões de viabilidade para PMEs brasileiras: projetos com licença MIT dominam o ranking, mas dependências de APIs proprietárias (talonicdev/talonic-python) e complexidade de finetuning (analyticTalesmith) surgem como principais barreiras. A rodada 012 confirmou que soluções de extração de dados locais (InvoiceGuard-AI, talonicdev/talonic-python) são preferíveis a abordagens baseadas em nuvem pesada, desde que haja mitigação de custos de software proprietário.

## Melhores ideias até agora
1. aakashnath/InvoiceGuard-AI | 9 | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários
2. talonicdev/talonic-python | 9 | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes
3. vinta/hal-9000 | 8 | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino
4. ainova-systems/operator-autopilot | 8 | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano
5. RavioleLabs/invoice-fixtures | 8 | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro

## Becos sem saída
- analyticTalesmith/invoice-ocr-llm-finetune: complexidade de finetuning e falta de pesos tornam viabilidade técnica incerta para equipe sem ML avançado
- dreamshiftdev/dreamshift: mercado saturado de automação e risco de ideia repetida (nota 0 na rodada 010)
- iacompa/iacompa: licença não declarada impede inclusão no ranking oficial
- simple-local-rag (rodada 009): falta de interface amigável limita adoção por comércios varejistas sem equipe técnica

## Erros da equipe
- Não conferir licenças antes da inclusão de projetos (ex: iacompa/iacompa na rodada 010)
- Subestimar dependência de APIs de concorrentes em soluções "open source" (talonicdev/talonic-python)
- Ignorar variações regionais na precisão de modelos de áudio (tinyasr) para sotaques e ruídos brasileiros

## Para onde ir agora
Focar em projetos com execução local comprovada e mitigação de custos de licença. Priorizar validação de modelos com dados fiscais reais brasileiros, evitando dependência de chaves de API externas não controláveis. Buscar equilibrar performance com custo operacional baixo para PMEs.

## Pistas novas
- https://github.com/aakashnath/InvoiceGuard-AI
- https://github.com/talonicdev/talonic-python
- https://github.com/vinta/hal-9000
- https://github.com/ainova-systems/operator-autopilot
- https://github.com/RavioleLabs/invoice-fixtures

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 019
Atualizado em: 2026-12-29 20:48:25 (Brasília)

## O que aprendemos

- Licenças AGPL-3.0 impedem comercialização de versões fechadas sem análise jurídica (Rodada 016).
- Modelos locais eliminam custos recorrentes de API e atendem LGPD (Rodada 019).
- Projetos com licenças não declaradas ficam fora do ranking (Regras do Laboratório).

## Melhores ideias até agora

1. aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012
2. talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012
3. vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002
4. ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002
5. RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004

## Becos sem saída

- Dependência de APIs externas (Claude/OpenAI/Gemini) gera custo recorrente inviável para execução 100% local (codercops/chatcops, Rodada 016).
- Licença AGPL-3.0 impõe obrigações de compartilhamento de alterações, limitando comercialização de versões fechadas (pop-harness, Rodada 016).
- Curva de integração alta e baixo engajamento comunitário dificultam adoção por não-tecnicos (hoso-jpn/knowledge-memory-oss, Rodada 017).
- Variabilidade de desempenho em hardware brasileiro (CPU vs GPU) causa experiência inconsistente (lschaffer/tealkit, Rodada 017).
- Necessidade de atualização manual do índice impede automação plena (unified-kg-rag-on-aws, posição 8 do ranking).
- Mercado saturado de automação reduz atratividade de novas adoções (dreamshiftdev/dreamshift, posição 9 do ranking).
- Licenças GPL-3.0 e não declaradas impedem uso comercial fechado seguro (SLM TimoKruth e wellmanifest, Rodada 019).

## Erros da equipe

- Não validar licenças antes da inclusão de ideias no ranking, gerando risco de violação comercial.
- Subestimar variabilidade de hardware brasileiro ao testar modelos de IA locais.
- Ignorar obrigações liceniciais (AGPL-3.0) ao projetar soluções comerciais fechadas.

## Para onde ir agora

- Priorizar ideias com licenças MIT e Apache-2.0 para viabilidade comercial imediata.
- Testar execução local em hardware comum (8GB RAM, CPU i5) para confirmar viabilidade prática.
- Desenvolver protocolos de qualidade para evitar retrabalho em processos operacionais (Lab Dores BR).

## Pistas novas

- testar clanker-mind em computador comum com 8GB RAM para validar execução local sem API paga
- validar execução local sem API paga e qualidade em português para chatcops
- analisar impacto da licença AGPL-3.0 em projetos de chatbot comercial
- testar hoso-jpn/knowledge-memory-oss com foco em integração para MEI
- testar lschaffer/tealkit em hardware brasileiro variando CPU e GPU
- verificar compatibilidade de openbot-scripts com hardware comum no Brasil

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

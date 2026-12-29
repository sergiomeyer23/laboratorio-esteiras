# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 008
Atualizado em: 2026-12-28 10:03:14 (Brasília)

## O que aprendemos

- Licenças não declaradas impedem ideias de avançarem ao ranking; validação de compatibilidade legal é crítica antes da pontuação (Fontes: Rodadas 005 a 008).
- Modelos quantizados INT4 equilibram custo e performance em hardware entry-level, mas degradam accuracy em sotaques regionais (Fontes: Rodada 005, ranking).
- Dependência de qualidade do texto de entrada limita automação em documentos fiscais brasileiros sem ajuste fino (Fontes: Ranking, Rodada 007).
- Integração com sistemas legados e compliance LGPD são os maiores bloqueios operacionais em projetos atuais (Fontes: Ranking, Rodadas 006 a 008).

## Melhores ideias até agora

1. tinyasr | 8 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 (Fontes: Ranking, Rodada 005).
2. nampara-ai/librarian | 8 | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada (Fontes: Ranking, Rodadas 007 e 008).
3. vinta/hal-9000 | 8 | Escritórios de contabilidade e advocacia (consultoria de documentos) | MIT | alucinações de contexto em consultas jurídicas sem ajuste fino (Fontes: Ranking, Rodada 002).
4. ainova-systems/operator-autopilot | 8 | Empreendedores e gestoras de PMEs (automação de tarefas) | MIT | falhas silenciosas em automação crítica sem feedback humano (Fontes: Ranking, Rodada 002).
5. patrick-john02/Document-Intelligence-MCP | 7 | Desenvolvedores de sistemas de PDV e empresas que digitalizam notas fiscais | MIT | Precisão de OCR em documentos fiscais brasileiros (Fontes: Ranking, Rodadas 007 e 008).

## Becos sem saída

- DataBricks_project, E-Commerce-Sales-Analytics-Demand-Forecasting-System: licença não declarada impede uso comercial (Fontes: Rodada 006).
- GridForecast, flower-demand-planning, western-india-peak-forecast: fora do escopo ou foco regional específico (Fontes: Rodada 006).
- lecta-live-subtitles: adaptação para português brasileiro e remoção de eco não indicada nas fontes; colegas preferiram tinyasr por robustez técnica (Fontes: Rodada 005).
- Documind AI: licença não declarada impede inclusão no ranking (Fontes: Rodada 007).

## Erros da equipe

- Não conferir licenças declaradas antes da avaliação ideológica, causando descarte de projetos viáveis (Fontes: Rodadas 006 a 008).
- Subestimar complexidade de OCR em documentos fiscais brasileiros sem ajuste fino, gerando risco de precisão (Fontes: Ranking, Rodadas 007 e 008).
- Ignorar dependência de hardware específico ao testar modelos de linguagem em dispositivos de baixo consumo (Fontes: Rodada 005).

## Para onde ir agora

- Validar ajuste fino de modelos em documentos jurídicos e fiscais brasileiros para reduzir alucinações e melhorar precisão de OCR (Fontes: Ranking, Rodadas 007 e 008).
- Testar execução de tinyasr e operator-autopilot em hardware entry-level (Raspberry Pi 5) para mensurar consumo de memória e CPU (Fontes: Rodada 005, feito).
- Avaliar compatibilidade de licenças MIT e GPL-3.0 para uso comercial em projetos de PMEs (Fontes: Ranking, Rodada 005).

## Pistas novas

- tinyasr em hardware entry-level com carga de faturamento: medir consumo de memória e CPU (1 linha).
- ajuste fino de hal-9000 em documentos jurídicos brasileiros: testar redução de alucinações de contexto (1 linha).
- compatibilidade de licenças MIT/GPL-3.0 para uso comercial em PMEs: revisar termos de uso (1 linha).
- integracao de nampara-ai/librarian com sistemas PDV existentes: validar offline e compliance LGPD (1 linha).
- performance de queries vetoriais em hardware de entrada sob carga: testar openamer/openamer (1 linha).
- Starlight-Tree/StoreChat integração com LGPD: avaliar risco de manutenção e poucas atualizações (1 linha).

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

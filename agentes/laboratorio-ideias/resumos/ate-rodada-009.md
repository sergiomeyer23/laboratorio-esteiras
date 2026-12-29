# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 009
Atualizado em: 2026-12-28 14:04:59 (Brasília)

## O que aprendemos
As rodadas 001 a 009 mostraram que ideias com licenças MIT e Apache-2.0 dominam o ranking, enquanto licenças não declaradas impedem uso comercial. A precisão em sotaques regionais brasileiros e OCR em documentos fiscais continua sendo o maior desafio técnico. O compliance LGPD surgiu como requisito não negociável para soluções locais.

## Melhores ideias até agora
1. **vinta/hal-9000** | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002
2. **ainova-systems/operator-autopilot** | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002
3. **RavioleLabs/invoice-fixtures** | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004
4. **tinyasr** | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005
5. **nampara-ai/librarian** | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007

## Becos sem saída
- **DataBricks_project** e **E-Commerce-Sales-Analytics-Demand-Forecasting-System**: licenças não declaradas impedem uso comercial [006]
- **GridForecast**: foco em eletricidade 2050, fora do escopo de PMEs [006]
- **western-india-peak-forecast**: específico para Índia, irrelevante para mercado brasileiro [006]
- **Documind AI**: licença não declarada, viabilidade indeterminada [007]
- **simple-local-rag**: falta de interface amigável limita adoção por comércios [009]

## Erros da equipe
- Subestimar a complexidade do padrão fiscal brasileiro ao testar modelos de faturamento [004]
- Não validar OCR em documentos fiscais brasileiros antes da classificação [007]
- Ignorar requisitos de LGPD em arquiteturas de nuvem inicial [008]

## Para onde ir agora
Validar modelos de ASR e OCR com datasets reais de brasileiros. Automatizar atualização de índices em soluções RAG para reduzir custo operacional. Testar compatibilidade LGPD em classificadores de documentos offline.

## Pistas novas
https://github.com/nampara-ai/librarian
https://github.com/tinyasr
https://github.com/RavioleLabs/invoice-fixtures
https://github.com/ainova-systems/operator-autopilot
https://github.com/vinta/hal-9000
https://github.com/patrick-john02/Document-Intelligence-MCP
Feito: testar Nampara AI Librarian com dataset de notas fiscais simples para validar classificação offline e compliance LGPD.
Pendente: coletar dataset local de documentos comerciais brasileiros para teste de ajuste fino nos modelos selecionados.
Próxima tarefa: validar precisão de OCR em documentos fiscais brasileiros com modelos quantizados INT4.

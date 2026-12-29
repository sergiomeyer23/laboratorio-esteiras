# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 004
Atualizado em: 2026-12-27 22:02:47 (Brasília)

## O que aprendemos
As rodadas 001 a 004 consolidaram que RAG local e execução offline são viáveis para pequenos negócios no Brasil, mitigando LGPD e reduzindo custos com licenças de BI nuvem. A extração de dados fiscais (notas fiscais, boletos) permanece como o maior desafio devido à complexidade do padrão brasileiro (Sefaz, códigos de barra) e à falta de licenças claras em muitos projetos. Modelos pequenos em hardware de entrada mostram performance limitada para queries vetoriais sob carga, exigindo ajuste fino ou otimizações de indexação.

## Melhores ideias até agora
1. **vinta/hal-9000** — Nota 8 — Licença: MIT — Escritórios de contabilidade e advocacia (consultoria de documentos) — não apurado — alucinações de contexto em consultas jurídicas sem ajuste fino — Fonte: [1][2][5]
2. **ainova-systems/operator-autopilot** — Nota 8 — Licença: MIT — Empreendedores e gestoras de PMEs (automação de tarefas) — não apurado — falhas silenciosas em automação crítica sem feedback humano — Fonte: [1][2][5]
3. **RavioleLabs/invoice-fixtures** — Nota 8 — Licença: MIT — Desenvolvedores/startups de IA — 2 semanas — Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz) — Fonte: [5]
4. **openamer/openamer** — Nota 7 — Licença: Apache-2.0 — Pequenos varejos (análise de vendas/estoque) — não apurado — performance de queries vetoriais em hardware de entrada sob carga — Fonte: [1][2][5]
5. **vsokoltsov/invoices-ocr** — Nota 4 — Licença: não declarada — Contadores/PMEs — 6 semanas — Licença não declarada impede uso comercial direto; modelo treinado em layouts internacionais, não brasileiros — Fonte: [5]

## Becos sem saída
Projetos com licença não declarada (ex.: invoices-ocr, LedgerLens) são excluídos do ranking comercial. Modelos não ajustados para o contexto brasileiro (Sefaz, padrões fiscais locais) geram resultados imprecisos em OCR e RAG. Execução 100% em CPU de hardware de entrada não suporta queries vetoriais complexas em grandes volumes de faturamento sem degradação de performance.

## Erros da equipe
Não validar licenças nas fases iniciais levou à inclusão de ideias posteriormente inabilitadas. Subestimar a complexidade do padrão fiscal brasileiro ao usar modelos treinados internacionalmente. Ignorar a necessidade de ajuste fino em domínios jurídicos e contábeis, resultando em alucinações de contexto.

## Para onde ir agora
Validar ajuste fino de modelo em documentos jurídicos brasileiros para o repositório hal-9000. Testar execução do operator-autopilot em distribuições Linux de baixo custo e medir performance de queries vetoriais em hardware entry-level com carga de faturamento. Desenvolver wrappers ou fine-tuning com dados sintéticos brasileiros para invoice-fixtures.

## Pistas novas
https://github.com/vinta/hal-9000
https://github.com/ainova-systems/operator-autopilot
https://github.com/RavioleLabs/invoice-fixtures
https://github.com/openamer/openamer
https://github.com/vsokoltsov/invoices-ocr

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

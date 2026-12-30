# Resumo do Laboratório de Ideias

Rodadas cobertas: até 022
Atualizado em: 2026-12-30 00:32:16 (Brasília)

## Última rodada (022): previsão de demanda e reposição de estoque com código aberto

Proposta: Ferramenta local de previsão de demanda e reposição para pequenas fábricas de embalagens descartáveis no Brasil

### Problema
- Problema: Compradores de embalagens decidem pedidos semanais pela regra do ano passado, gerando excesso de estoque ou falta em picos sazonais
- Fonte: https://github.com/Yu-ChangCheng/manufacturing-forecasting-framework — trecho conferido pelo código: "Open a spreadsheet, choose a product, and see the forecasts you could have made before orders arrived."

### Quem paga
- Quem paga: Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais.
- Por que pagaria (hipótese): Para reduzir excesso de estoque e falta em picos sazonais, testando pedidos com histórico local e sem depender de ERP caro.
- Alternativa paga: ERP ou sistema de gestão com previsão de demanda, como a TOTVS citada nas fontes como aliado na gestão de estoque.
- Preço publicado: não apurado
- Fonte: https://www.totvs.com/blog/gestao-logistica/previsao-de-demanda — trecho conferido pelo código: "A previsão de demanda é uma ferramenta essencial para o planejamento estratégico"

### Vantagem
- Alternativa simples: Hoje o comprador decide o pedido semanal pela regra do ano passado, sem comparar com um modelo nem testar cenários de estoque e frete.
- Vantagem concreta: A ferramenta permite replay cronológico com o histórico próprio, comparando a regra do ano passado com Random Forest e testando pedidos com estoque e frete antes de comprar, como no exemplo em que o modelo previu 120 cartons contra 90 do ano passado.
- Maior risco: A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares.

### Viabilidade
- Peça técnica: Yu-ChangCheng/manufacturing-forecasting-framework (https://github.com/Yu-ChangCheng/manufacturing-forecasting-framework)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-16, 78 estrelas
- Execução: local
- Requisitos: Python e Random Forest; app local com planilha; 'não documentado' além disso no conteúdo
- Menor versão para uma pessoa: A menor versão roda um app local em Python que lê uma planilha de histórico de vendas e gera previsão mensal de demanda com Random Forest e baselines transparentes.
- Prazo (estimativa): 4 semana(s)

### Experimento
- Entrada: Histórico sintético de 24 meses de demanda mensal para 3 SKUs de embalagens descartáveis (copos, pratos, bandejas), totalizando 72 registros, com sazonalidade e picos simulados
- Saída esperada: Previsão do mês seguinte para cada SKU, comparando a regra 'mesmo mês do ano passado' com o Random Forest, mais erro absoluto de cada abordagem
- Métrica: MAPE (erro percentual absoluto médio) da previsão mensal por SKU
- Meta de sucesso: MAPE do modelo <= 15% e redução de pelo menos 20% em relação ao MAPE da regra do ano passado
- Limite de reprovação: MAPE do modelo >= MAPE da regra do ano passado ou MAPE do modelo > 30%

### Decisão
Decisão: SEGUIR

- Motivo: Nichos de pequenas fábricas de embalagens descartáveis têm dor concreta de reposição e o experimento mede MAPE com meta realista usando histórico local.
- Próximo passo verificável: Implementar app local em Python com Random Forest e replay cronológico nos 24 meses sintéticos de 3 SKUs, calcular MAPE do modelo e da regra do ano passado, concluindo quando o MAPE do modelo for <=15% e 20% menor que a regra.

## Ranking

Licença conferida na API do GitHub antes da análise. Ideia sem licença declarada fica fora do ranking.

| Posição | Ideia | Nota | Licença | Quem paga | Semanas | Maior risco | Rodada |
|---|---|---|---|---|---|---|---|
| 1 | aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012 |
| 2 | talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012 |
| 3 | zackees/transcribe-anything | 9 | MIT | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias. | 021 |
| 4 | vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002 |
| 5 | ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002 |
| 6 | RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004 |
| 7 | tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005 |
| 8 | nampara-ai/librarian | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007 |
| 9 | unified-kg-rag-on-aws | 8 | Apache-2.0 | empresa (escritório de advocacia/contabilidade) | 2 | necessidade de atualização manual do índice | 009 |
| 10 | dreamshiftdev/dreamshift | 8 | MIT | Escritórios de contabilidade e PMEs (adoção comunitária) | incerta | mercado saturado de automação | 010 |
| 11 | Macenajp/Security-Log-Analyzer | 8 | MIT | PMEs e escritórios de contabilidade (serviço de segurança e auditoria) | 6 | Necessidade de conhecimento técnico para configuração de logs em ambientes brasileiros diversificados | 011 |
| 12 | analyticTalesmith/invoice-ocr-llm-finetune | 8 | MIT | Desenvolvedor (Indie/Estúdio) | 4 | Complexidade de finetuning e falta de pesos | 012 |
| 13 | lektohq/lekto | 8 | GPL-3.0 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno | 015 |
| 14 | metadist/synaplan | 8 | Apache-2.0 | PME que quer canal próprio no WhatsApp sem taxa mensal | 5 | Orquestração de contexto consistente across WhatsApp e e-mail usando modelos locais; risco de vazamento de dados sensíveis | 017 |
| 15 | habanada/BadgerPilot | 8 | MIT | empresa/ferramenta de dev | 8 | configuração complexa de pipelines | 018 |
| 16 | clanker-mind | 8 | MIT | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos | 019 |
| 17 | Yu-ChangCheng/manufacturing-forecasting-framework | 8 | MIT | Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais. | 4 | A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares. | 022 |
| 18 | openamer/openamer | 7 | Apache-2.0 | Pequenos varejos (análise de vendas/estoque) | não apurado | performance de queries vetoriais em hardware de entrada sob carga | 002 |
| 19 | patrick-john02/Document-Intelligence-MCP | 7 | MIT | Desenvolvedores de sistemas de PDV e empresas que digitalizam notas fiscais | 4 semanas | Precisão de OCR em documentos fiscais brasileiros | 007 |
| 20 | sentinel-rag | 7 | MIT | empresa (multinacional/grandes firmas) | 3 | complexidade de sincronização de políticas | 009 |

# Resumo do Laboratório de Ideias

Rodadas cobertas: até 023
Atualizado em: 2026-12-30 15:26:28 (Brasília)

## Última rodada (023): classificação de documentos em português com modelos abertos

Proposta: Ferramenta local de análise de layout de PDF para classificar automaticamente páginas de processos administrativos em prefeituras brasileiras conforme o plano de classificação arquivística.

### Problema
- Problema: Servidores públicos de prefeituras brasileiras precisam classificar manualmente documentos digitalizados em PDF segundo o plano de classificação arquivística, exigência legal que consome tempo e gera erros de indexação.
- Fonte: https://github.com/huridocs/pdf-document-layout-analysis — trecho conferido pelo código: "segmentation and classification of different parts of PDF pages"

### Quem paga
- Quem paga: Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados
- Por que pagaria (hipótese): A classificação adequada de registros é exigência legal em órgãos públicos e impacta eficiência, segurança da informação e atendimento à população
- Alternativa paga: AgilDoc GED (serviço de gerenciamento eletrônico de documentos para pequenas empresas)
- Preço publicado: R$ 2.800,00 (GED BASIC) ou R$ 5.400,00 (GED PLUS)
- Fonte: https://agildoc.com.br/planos-de-gestao-documental/planos-de-ged-gerenciamento-eletronico-de-documentos — trecho conferido pelo código: "AGILDOC GED BASIC - GED + Armazenamento Digital de até 100.000 páginas"

### Vantagem
- Alternativa simples: Hoje servidores públicos leem cada página digitalizada e atribuem manualmente o código do plano de classificação arquivística, o que consome tempo e gera erros de indexação.
- Vantagem concreta: A ferramenta analisa localmente o layout das páginas (títulos, tabelas, texto) para sugerir a classe arquivística, reduzindo triagem manual sem depender de API paga, ao contrário do AgilDoc GED que é um serviço comercial.
- Maior risco: A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente.

### Viabilidade
- Peça técnica: huridocs/pdf-document-layout-analysis (https://github.com/huridocs/pdf-document-layout-analysis)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-10-29, 1371 estrelas
- Execução: local
- Requisitos: Docker (com suporte a GPU opcional), Tesseract OCR (150+ idiomas), Ollama para tradução opcional; interface Gradio e API REST incluídas no container
- Menor versão para uma pessoa: Implantar o container Docker, enviar PDFs via Gradio ou API REST para obter análise de layout, OCR e ordem de leitura, e aplicar regras do plano de classificação arquivística para rotular cada página
- Prazo (estimativa): 4 semana(s)

### Experimento
- Entrada: 50 PDFs sintéticos (5 por classe) gerados com layouts variados de títulos, tabelas e texto representando 10 classes do plano de classificação arquivística, com gabarito anotado
- Saída esperada: classe arquivística sugerida para cada página do PDF
- Métrica: acurácia de classificação de página em relação ao gabarito anotado
- Meta de sucesso: acurácia >= 80% das páginas classificadas corretamente
- Limite de reprovação: acurácia < 60% das páginas classificadas corretamente

### Decisão
Decisão: CONSERTAR

- Motivo: O preço publicado do AgilDoc GED não consta nas fontes fornecidas, então o campo de preço deve ser corrigido para 'não apurado' antes de validar a viabilidade comercial.
- Próximo passo verificável: Substituir o valor 'R$ 2.800,00 / R$ 5.400,00' por 'não apurado' na análise e verificar se existe fonte com preço publicado para a alternativa paga; se não houver, manter 'não apurado'.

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
| 18 | huridocs/pdf-document-layout-analysis | 8 | Apache-2.0 | Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados | 4 | A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente. | 023 |
| 19 | openamer/openamer | 7 | Apache-2.0 | Pequenos varejos (análise de vendas/estoque) | não apurado | performance de queries vetoriais em hardware de entrada sob carga | 002 |
| 20 | patrick-john02/Document-Intelligence-MCP | 7 | MIT | Desenvolvedores de sistemas de PDV e empresas que digitalizam notas fiscais | 4 semanas | Precisão de OCR em documentos fiscais brasileiros | 007 |

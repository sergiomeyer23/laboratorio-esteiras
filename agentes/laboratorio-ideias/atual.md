# Resumo do Laboratório de Ideias

Rodadas cobertas: até 027
Atualizado em: 2026-12-31 21:27:51 (Brasília)

## Última rodada (027): modelos pequenos rodando em computador comum

Proposta: Serviço local que converte fotos de provas e apostilas com fórmulas em Markdown para professores de cursinho brasileiros.

### Problema
- Problema: Professores de matemática e física em cursinhos brasileiros perdem tempo redigitando fórmulas e tabelas de imagens de provas e apostilas.
- Fonte: https://github.com/breezedeus/Pix2Text — trecho conferido pelo código: "A free alternative to Mathpix, empowering seamless conversion of visual content into text-based representations."

### Quem paga
- Quem paga: professores de matemática e física de cursinhos preparatórios brasileiros (ENEM e vestibulares) que digitalizam provas e apostilas
- Por que pagaria (hipótese): para economizar tempo redigitando fórmulas e tabelas em LaTeX/Markdown ao converter fotos de provas e apostilas
- Alternativa paga: ChatGPT Business (OpenAI), usado como serviço pago de IA para tarefas de produtividade
- Preço publicado: US$ 20/mês com cobrança anual (US$ 25/mês com cobrança mensal) — licença padrão
- Fonte: https://openai.com/pt-BR/business/pricing — trecho conferido pelo código: "Licença padrão US$ 20 / mês Ideal para o trabalho do dia a dia US$ 20/mês com cobrança anual."

### Vantagem
- Alternativa simples: Professores redigitam fórmulas e tabelas manualmente ou enviam imagens para serviços pagos como Mathpix e ChatGPT, com custo por uso e envio de material para a nuvem.
- Vantagem concreta: Pix2Text roda localmente em computador comum com modelos pequenos, convertendo imagens de provas em Markdown com fórmulas LaTeX sem API paga e sem enviar dados para terceiros.
- Maior risco: A precisão pode cair em fórmulas manuscritas ou layouts complexos, e a instalação local exige conhecimento técnico; o serviço online oficial cobre apenas chinês simplificado e inglês.

### Viabilidade
- Peça técnica: breezedeus/Pix2Text (https://github.com/breezedeus/Pix2Text)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-23, 3311 estrelas
- Execução: misto
- Requisitos: Python3 com Pix2Text e modelos small locais para layout, tabelas, fórmulas e texto; a versão VLM opcional usa modelos fechados via interface VLM/LiteLLM.
- Menor versão para uma pessoa: A menor versão recebe uma foto de prova ou apostila e gera Markdown com texto, tabelas e fórmulas usando os modelos small locais do Pix2Text.
- Prazo (estimativa): 4 semana(s)

### Experimento
- Entrada: 30 imagens públicas de páginas de provas de matemática (ENEM/vestibulares) com fórmulas e tabelas, usadas como entrada de teste.
- Saída esperada: Arquivos Markdown locais com texto, tabelas e fórmulas em LaTeX gerados pelo Pix2Text.
- Métrica: Acurácia de fórmulas LaTeX extraídas por página em comparação com gabarito manual.
- Meta de sucesso: Pelo menos 85% das fórmulas reconhecidas corretamente em pelo menos 25 das 30 imagens.
- Limite de reprovação: Menos de 60% das fórmulas reconhecidas corretamente em mais de 10 das 30 imagens.

### Decisão
Decisão: SEGUIR

- Motivo: Professores de cursinho perdem tempo redigitando fórmulas de provas e apostilas, e a alternativa paga (ChatGPT Business) custa US$20/mês; Pix2Text roda localmente em computador comum sem API paga.
- Próximo passo verificável: Instalar Pix2Text localmente e processar 30 imagens públicas de provas de matemática (ENEM/vestibulares) com fórmulas e tabelas, gerando Markdown com LaTeX e medindo a acurácia contra gabarito manual; concluir se pelo menos 85% das fórmulas são reconhecidas corretamente em 25 das 30 imagens.

## Ranking

Licença conferida na API do GitHub antes da análise. Ideia sem licença declarada fica fora do ranking.

| Posição | Ideia | Nota | Licença | Quem paga | Semanas | Maior risco | Rodada |
|---|---|---|---|---|---|---|---|
| 1 | aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012 |
| 2 | talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012 |
| 3 | zackees/transcribe-anything | 9 | MIT | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias. | 021 |
| 4 | breezedeus/Pix2Text | 9 | MIT | professores de matemática e física de cursinhos preparatórios brasileiros (ENEM e vestibulares) que digitalizam provas e apostilas | 4 | A precisão pode cair em fórmulas manuscritas ou layouts complexos, e a instalação local exige conhecimento técnico; o serviço online oficial cobre apenas chinês simplificado e inglês. | 027 |
| 5 | vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002 |
| 6 | ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002 |
| 7 | RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004 |
| 8 | tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005 |
| 9 | nampara-ai/librarian | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007 |
| 10 | unified-kg-rag-on-aws | 8 | Apache-2.0 | empresa (escritório de advocacia/contabilidade) | 2 | necessidade de atualização manual do índice | 009 |
| 11 | dreamshiftdev/dreamshift | 8 | MIT | Escritórios de contabilidade e PMEs (adoção comunitária) | incerta | mercado saturado de automação | 010 |
| 12 | Macenajp/Security-Log-Analyzer | 8 | MIT | PMEs e escritórios de contabilidade (serviço de segurança e auditoria) | 6 | Necessidade de conhecimento técnico para configuração de logs em ambientes brasileiros diversificados | 011 |
| 13 | analyticTalesmith/invoice-ocr-llm-finetune | 8 | MIT | Desenvolvedor (Indie/Estúdio) | 4 | Complexidade de finetuning e falta de pesos | 012 |
| 14 | lektohq/lekto | 8 | GPL-3.0 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno | 015 |
| 15 | metadist/synaplan | 8 | Apache-2.0 | PME que quer canal próprio no WhatsApp sem taxa mensal | 5 | Orquestração de contexto consistente across WhatsApp e e-mail usando modelos locais; risco de vazamento de dados sensíveis | 017 |
| 16 | habanada/BadgerPilot | 8 | MIT | empresa/ferramenta de dev | 8 | configuração complexa de pipelines | 018 |
| 17 | clanker-mind | 8 | MIT | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos | 019 |
| 18 | Yu-ChangCheng/manufacturing-forecasting-framework | 8 | MIT | Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais. | 4 | A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares. | 022 |
| 19 | huridocs/pdf-document-layout-analysis | 8 | Apache-2.0 | Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados | 4 | A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente. | 023 |
| 20 | vicharanashala/cp1 | 8 | MIT | Clínicas veterinárias brasileiras pequenas que recebem dezenas de mensagens repetidas por dia no WhatsApp | 4 | Exige instalar Node.js e MongoDB localmente e, para busca semântica real, configurar chaves de API rotacionadas; adoção pode ser limitada por falta de suporte técnico na clínica. | 024 |

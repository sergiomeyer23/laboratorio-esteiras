# Resumo do Laboratório de Ideias

Rodadas cobertas: até 029
Atualizado em: 2027-01-01 15:51:39 (Brasília)

## Última rodada (029): transcrição e ditado em português com modelos abertos

Proposta: Ditado médico em tempo real rodando localmente para pronto-socorros brasileiros, transcrevendo laudos em português sem enviar áudio para a nuvem.

### Problema
- Problema: Médicos de pronto-socorro brasileiros ditam laudos em português e precisam de transcrição imediata, mas hesitam em enviar áudio de pacientes para serviços externos por causa da LGPD.
- Fonte: https://github.com/alesaccoia/VoiceStreamAI — trecho conferido pelo código: "Near-Realtime audio transcription using self-hosted Whisper and WebSocket in Python/JS"

### Quem paga
- Quem paga: Médicos de pronto-socorro brasileiros que ditam laudos e precisam de transcrição imediata sem enviar áudio de pacientes para a nuvem.
- Por que pagaria (hipótese): Eles pagariam para acelerar a produção de laudos em português mantendo o áudio local e reduzindo risco de exposição de dados de pacientes.
- Alternativa paga: TranscritorAi, serviço brasileiro de transcrição por assinatura.
- Preço publicado: R$ 9,90/mês no plano Standard ou R$ 49,90/mês no plano Pro.
- Fonte: https://transcritorai.com/planos — trecho conferido pelo código: "Standard Para uso leve e regular. R$ 9,90 /mês 100 transcrições por mês Criar conta e escolher"

### Vantagem
- Alternativa simples: Hoje o médico dita e uma secretária ou o próprio médico digita o laudo depois, ou envia áudio para um serviço de transcrição na nuvem, o que levanta preocupações com LGPD.
- Vantagem concreta: Transcrição em tempo real no próprio computador, sem enviar áudio de pacientes para a nuvem, reduzindo latência e risco de vazamento de dados sensíveis.
- Maior risco: Rodar Whisper localmente pode ser lento em computador comum sem GPU e a precisão em terminologia médica em português pode ser insuficiente sem ajuste.

### Viabilidade
- Peça técnica: alesaccoia/VoiceStreamAI (https://github.com/alesaccoia/VoiceStreamAI)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-13, 962 estrelas
- Execução: misto
- Requisitos: Python 3.8+, transformers, pyannote.core, pyannote.audio, websockets, asyncio, sentence-transformers, faster-whisper, navegador com JavaScript e, para Pyannote VAD, token HuggingFace; alternativa sem token usa Silero VAD com modelo Whisper pequeno.
- Menor versão para uma pessoa: Uma versão mínima roda um servidor Python local com WebSocket, VAD local e faster-whisper, exibindo a transcrição em tempo real no navegador.
- Prazo (estimativa): 4 semana(s)

### Experimento
- Entrada: 20 frases clínicas sintéticas em português geradas por TTS (voz brasileira), com texto de referência, totalizando ~3 minutos de áudio
- Saída esperada: transcrição em texto exibida no navegador com marcação de tempo de cada segmento
- Métrica: latência entre fim da fala e exibição da transcrição (segundos) e taxa de erro de palavras (WER) em português
- Meta de sucesso: latência mediana < 4 s e WER <= 15% nas 20 frases
- Limite de reprovação: latência mediana > 10 s ou WER > 30% em mais de 5 frases

### Decisão
Decisão: CONSERTAR

- Motivo: A proposta promete execução local sem nuvem, mas depende de token HuggingFace para Pyannote VAD e o experimento usa áudio sintético por TTS em vez de ditado real, não validando precisão em terminologia médica nem a experiência prática.
- Próximo passo verificável: Substituir Pyannote VAD por Silero VAD (sem token externo) e gravar 5 ditados reais de médico com consentimento para comparar WER contra as 20 frases sintéticas, verificando se a latência mediana permanece abaixo de 4 s em computador comum sem GPU.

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

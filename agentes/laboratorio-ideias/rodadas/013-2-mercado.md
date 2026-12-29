# Rodada 013 · Mercado

Tema: transcrição e ditado em português com modelos abertos
Gerado em: 2026-12-29 00:11:10 (Brasília)

## Conferi o colega

InvoiceGuard-AI atende a uma dor clara de contadores e PMEs que lidam com faturas erradas, mas não há informações sobre quem pagaria nem preço de mercado. A peça tem licença MIT e funciona localmente, o que agrada o perfil "sem API proprietária" da rodada, mas falta validar se o cliente brasileiro pagaria por esse tipo de automação fiscal.

Whisper Medium Português é peça de base sólida para ditado em português. Como não tem preço anunciado e é de código aberto, qualquer um pode usar. A dor seria a necessidade de transcrever áudios em português sem depender de serviços pagos ou de nuvem. Concorrente real com preço não aparece nas fontes. A LGPD pesa se os áudios contiverem dados pessoais, mas o modelo rodar localmente ajuda a atender essa regra. Nota fiscal e Pix não são aplicáveis aqui. Já existe solução boa e barata: o próprio modelo Whisper (versão grande) é gratuito e amplamente usado, mas a versão "medium" citada otimiza o equilibrio velocidade/precisão para hardware comum.

analyticTalesmith/invoice-ocr-llm-finetune foca em extrair dados de faturas usando OCR e LLM ajustado. Também tem licença MIT e código aberto. A dor seria a extração local de dados fiscais sem pagar serviços de nuvem caros. Concorrente com preço não aparece. A LGPD entra se os dados fiscais tiverem informações sensíveis; o processamento local ajuda, mas a nota fiscal brasileira tem formatos variados que exigem ajustes finos. Já existe solução boa e barata? Depende: o código está disponível, mas "conseguir contornar barreiras de pesos e dependências" exige conhecimento técnico, então para o usuário final pode não ser "barata" em termos de esforço de desenvolvimento.

## Conferi o colega

InvoiceGuard-AI: tipo de cliente seria contábeis e PMEs que emitem faturas complexas; dor: erros em documentos fiscais geram retrabalho e prejuízo contábil; concorrentes: não há preço nas fontes; regra brasileira: LGPD se houver dados de clientes, nota fiscal e Pix são partes do processo, mas o foco é validação local; solução boa e barata: não apurado se há produto comercial pronto, apenas peça de base.

Whisper Medium Português: tipo de cliente seria qualquer pessoa ou desenvolvedor que precise transcrever áudios em português sem custos de API; dor: necessidade de transcrição precisa em português com recursos limitados; concorrentes: não há preço nas fontes; regra brasileira: LGPD se áudio tiver dados pessoais; modelo local ajuda a cumprir regra; já existe solução boa e barata: o modelo Whisper (versão grande) é gratuito e amplamente utilizado, a versão "medium" citada apenas otimiza para hardware comum.

analyticTalesmith/invoice-ocr-llm-finetune: tipo de cliente seriam desenvolvedores ou empresas que precisam extrair dados de faturas sem serviços de nuvem caros; dor: extração local de dados fiscais para evitar custos de API; concorrentes: não há preço nas fontes; regra brasileira: LGPD e necessidade de nota fiscal; Pix não é foco; já existe solução boa e barata: o código está disponível, mas requer conhecimento técnico para ajustar pesos e dependências, então não é "barata" para usuário final sem desenvolvedor.

Feito: mapeamento de 7 ideias para productização em transcrição e ditado com modelos abertos.
Pendente: validação de viabilidade técnica e ajuste de escopo para projetos selecionados.
Próxima tarefa: rodada de definição de MVP para as duas nota 9 (InvoiceGuard-AI e analyticTalesmith/invoice-ocr-llm-finetune).


## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.42382 (arXiv, 2026-12-25)
- https://arxiv.org/abs/2612.41906 (arXiv, 2026-12-25)
- https://arxiv.org/abs/2612.41905 (arXiv, 2026-12-25)
- https://huggingface.co/jlondonobo/whisper-medium-pt (Página web, sem data)

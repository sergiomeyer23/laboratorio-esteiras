# Rodada 004 · Viabilidade

Tema: extração de dados de notas fiscais e boletos com IA aberta
Gerado em: 2026-12-27 22:02:08 (Brasília)

## Conferi o colega

**Invoice OCR Engine**
A viabilidade técnica depende da estabilidade do PaddleOCR com o BERT brasileiro. O projeto não publica preço de produto, apenas código. O maior risco é a compatibilidade com layouts fiscais brasileiros variados, já que o modelo foi treinado em dados internacionais. Sem licença declarada, há incerteza sobre uso comercial. A menor versão vendável exigiria ajuste fino (fine-tuning) com notas fiscais nacionais, o que eleva o custo de desenvolvimento.

**LedgerLens**
A proposta offline é atrativa para a realidade brasileira, mas o código fecha sem licença clara, o que inviabiliza a redistribuição em um produto fechado. O risco técnico principal é a acurácia do OCR offline em imagens de baixa qualidade, comuns em pequenas empresas. Para ser vendável, seria necessário garantir suporte a pelo menos os campos obrigatórios da Sefaz (CNPJ, total, impostos), o que demanda dataset próprio.

**invoice-fixtures**
A peça tem licença MIT, o que permite uso comercial direto. O maior risco é a fidelidade dos dados sintéticos replicarem a complexidade do padrão brasileiro (códigos de barras, campos específicos). Funciona como um *proof of concept* rápido e barato para testar extração, mas sozinho não cobre toda a cadeia de emissão. É a opção de menor esforço inicial, mas requer validação contra dados reais antes de fechar um produto.

**Concorrência e preço**
Nenhuma das fontes lista preço de produto final ou modelo de assinatura. Concorrentes comerciais (como AWS Textract ou soluções nacionais fechadas) não foram avaliados por falta de dados de preço nas fontes abertas.

**Viabilidade resumida**
Prototipar com *invoice-fixtures* (MIT) e *LedgerLens* (código aberto, sem licença) demanda baixo custo operacional, mas alto esforço técnico para adequação local. O risco de não sustentar a promessa de "pronto para uso" é alto sem ajuste fino com dados brasileiros.

Feito: Validado que projetos listados têm licenças variadas (MIT, não declarada) e nenhum preço de produto final foi encontrado nas descrições.

Pendente: Testar execução do operator-autopilot em distribuições Linux de baixo custo e medir performance de queries vetoriais em hardware entry-level com carga de faturamento.

Próxima tarefa: Validar ajuste fino de modelo em documentos jurídicos brasileiros para o repositório hal-9000.


## Páginas abertas nesta rodada
- https://github.com/vsokoltsov/invoices-ocr (GitHub, 2026-12-27)
- https://github.com/AnvishaAJawanjal/LedgerLens (GitHub, 2026-12-27)
- https://github.com/utkarshmankad/invoice-intel (GitHub, 2026-12-27)
- https://github.com/RavioleLabs/invoice-fixtures (GitHub, 2026-12-27)
- https://github.com/ENNOUAMANE/fatura-invoice-ai (GitHub, 2026-12-27)
- https://github.com/AlishaShaik1/Pay-Recover-Ai (GitHub, 2026-12-27)
- https://github.com/Bilal-03/invoice-extraction (GitHub, 2026-12-27)
- https://github.com/Sahanaa77/InvoCheck---Invoice-Extraction-System (GitHub, 2026-12-27)
- https://news.ycombinator.com/item?id=44145337 (Hacker News, 2025-05-31)
- https://news.ycombinator.com/item?id=47348462 (Hacker News, 2026-03-12)
- https://news.ycombinator.com/item?id=43368327 (Hacker News, 2025-03-14)
- https://www.yourfinanceworks.com (Hacker News, 2026-03-02)
- https://huggingface.co/ridwanlekan/OCR_invoice_Extraction (Hugging Face, 2023-07-07)
- https://github.com/invoice-x/invoice2data (Página web, sem data)
- https://invoicedataextraction.com/blog/open-source-ocr-invoice-extraction (Página web, sem data)

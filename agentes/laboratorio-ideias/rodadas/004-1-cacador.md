# Rodada 004 · Caçador

Tema: extração de dados de notas fiscais e boletos com IA aberta
Gerado em: 2026-12-27 22:02:08 (Brasília)

# Caçador do Laboratório de Ideias — Rodada 004: Extração de Dados com IA Aberta

## Achado 1: Invoice OCR Engine
**Em português:** Motor de OCR de Notas Fiscais  
**O que faz:** Combina PaddleOCR com reconhecimento de entidades nomeado por BERT para transformar imagens de notas fiscais em JSON estruturado, com extração de campos como números, partes, endereços totais, impostos e IBANs.  
**Peça de base:** [vsokoltsov/invoices-ocr](https://github.com/vsokoltsov/invoices-ocr) — licença não declarada.  
**Última atualização:** 2026-12-27.  
**Por que serviria no Brasil:** Resolve a extração automatizada de dados de notas fiscais emitidas no padrão brasileiro, reduzindo trabalho manual em contabilidade de pequenos negócios.

## Achado 2: LedgerLens
**Em português:** Plataforma de Processamento de Notas Fiscais  
**O que faz:** Oferece OCR offline, extração automatizada de dados, validação de notas e detecção de duplicatas, com exportação para CSV/Excel.  
**Peça de base:** [AnvishaAJawanjal/LedgerLens](https://github.com/AnvishaAJawanjal/LedgerLens) — licença não declarada.  
**Última atualização:** 2026-12-27.  
**Por que serviria no Brasil:** Funciona sem dependência de nuvem, atendendo a PMEs que exigem processamento de dados fiscais em ambiente offline ou com conectividade limitada.

## Achado 3: invoice-fixtures
**Em português:** Fixtures Sintéticos de Notas Fiscais  
**O que gera:** Textos sintéticos e PDFs de notas fiscais escaneadas com respostas exatas e um CLI local de pontuação para teste de extração de documentos.  
**Peça de base:** [RavioleLabs/invoice-fixtures](https://github.com/RavioleLabs/invoice-fixtures) — licença MIT.  
**Última atualização:** 2026-12-27.  
**Por que serviria no Brasil:** Fornece conjunto de dados sintéticos para treinamento e teste de modelos de extração, essencial para desenvolver soluções adaptadas ao contexto fiscal brasileiro sem depender de dados reais sensíveis.

Feito: Validar licenças e ajustar rankings conforme reconferência da API.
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

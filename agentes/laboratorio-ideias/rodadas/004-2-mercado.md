# Rodada 004 · Mercado

Tema: extração de dados de notas fiscais e boletos com IA aberta
Gerado em: 2026-12-27 22:02:08 (Brasília)

## Conferi o colega

**Achado 1 (Invoice OCR Engine):**
*   **Quem pagaria:** Contadores e donos de pequenos negócios que emitem notas fiscais impressas ou digitais e precisam lançar dados no sistema contábil.
*   **Dor:** Perda de tempo e alta taxa de erros ao digitar manualmente números, impostos e endereços de dezenas de notas por dia.
*   **Concorrentes com preço nas fontes:** Não apurado (nenhum dos projetos listados revela preço de produto final/serviço).
*   **Regra brasileira que pesa:** LGPD (ao manusear dados do cliente/fornecedor) e a obrigatoriedade de campos fiscais (CNPJ, total, impostos) para validade da nota.

**Achado 2 (LedgerLens):**
*   **Quem pagaria:** PMEs (Pequenas e Médias Empresas) que operam em áreas com internet instável ou exigem processamento de dados fiscalmente sensível sem envio à nuvem.
*   **Dor:** Dependência de conexão constante para processar faturas e risco de exposição de dados fiscais em servidores externos.
*   **Concorrentes com preço nas fontes:** Não apurado.
*   **Regra brasileira que pesa:** LGPD (processamento offline reduz risco de vazamento) e a necessidade de compatibilidade com o padrão de emissão eletrônica da Sefaz.

**Achado 3 (invoice-fixtures):**
*   **Quem pagaria:** Desenvolvedores e startups que estão criando ou melhorando modelos de IA para ler documentos fiscais no Brasil e precisam de dados de teste sintéticos.
*   **Dor:** Falta de conjuntos de dados rotulados para treinar modelos sem usar dados reais de clientes, o que viola normas de privacidade.
*   **Concorrentes com preço nas fontes:** Não apurado.
*   **Regra brasileira que pesa:** LGPD (uso de dados sintéticos evita exposição de informações pessoais reais).

**Existe solução boa e barata?**
Sim, para prototipagem. O *invoice-fixtures* (licença MIT) permite gerar dados de teste gratuitamente. Já o *LedgerLens* e o *Invoice OCR Engine* são códigos abertos que podem ser rodados localmente, evitando custos de assinatura, mas exigem conhecimento técnico para instalação e ajuste. Não há, nas fontes, uma solução "pronta para uso" comercialmente barata sem necessidade de configuração.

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

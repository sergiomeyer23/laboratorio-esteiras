# Rodada 020 · Mercado

Tema: extração de dados de notas fiscais e boletos com IA aberta
Gerado em: 2026-12-29 21:34:42 (Brasília)

## Conferi o colega

Analisando as fontes listadas, todas as oito propostas de código GitHub apresentam "licença não declarada", o que impede imediatamente qualquer uso comercial ou distribuição fechada no Brasil. O projeto folio (URL: https://github.com/samsaturn007-git/folio) menciona exportação CSV/SAP e estrutura para contas a pagar, mas a ausência de licença configura risco jurídico para quem busca lucro com o software. Apenas o vn-invoice-extractor (URL: https://github.com/philipsgn/vn-invoice-extractor) e o Invoice-OCR-Extraction (URL: https://github.com/jasnitha-c/Invoice-OCR-Extraction) mostram estrelas > 0, mas mesmo assim não revelam licença, o que torna inviável sua utilização em produto comercial sem reescrita completa ou obtenção de autorização dos autores.

As fontes acadêmicas (arXiv) discutem contexto, agentes autônomos e extração de documentos, mas não fornecem código pronto nem preços. Em termos regulatórios, a LGPD exige anonimização de dados pessoais ao processar documentos fiscais, e a emissão de NF-e via SEFAZ já estrutura o formato dos dados, reduzindo a complexidade de OCR, mas aumentando a necessidade de validação contra o modelo da nota. O Pix como meio de pagamento não afeta a extração de dados, mas reforça a necessidade de integração com bancos ou fintechs para conciliação.

Não existe na lista solução "boa e barata" pronta para comercialização no Brasil, pois a barreira central é a licença. Para PME brasileira, a dor seria: "Contabilidades gastam horas manuais digitando dados de notas fiscais e boletos, arriscando multas por erro na escrituração fiscal." Qualquer nova desenvolvida sobre essas bases precisaria garantir licença MIT, Apache ou similar antes de oferecer como serviço.

Feito: Confirmar que todas as 8 fontes GitHub têm licença não declarada, bloqueando uso comercial direto.

Pendente: Definir problema operacional de PME (ex: contabilidade de pequeno porte) e buscar ou criar alternativa com licença explícita para evitar bloqueios jurídicos.

Próxima tarefa: Pesquisar licenhas de projetos similares em repositórios públicos ou contatar autores das 3 propostas principais para solicitar clareação de licença antes de qualquer desenvolvimento.


## Páginas abertas nesta rodada
- https://github.com/Sridhar1305vel/invoice-ocr-validation-pipeline (GitHub, 2026-12-29)
- https://github.com/WadePTCZ/AxiomOCR (GitHub, 2026-12-29)
- https://github.com/samsaturn007-git/folio (GitHub, 2026-12-29)
- https://github.com/parhamesmaeilidev-cmd/documind (GitHub, 2026-12-29)
- https://github.com/philipsgn/vn-invoice-extractor (GitHub, 2026-12-29)
- https://github.com/jasnitha-c/Invoice-OCR-Extraction (GitHub, 2026-12-29)
- https://arxiv.org/abs/2612.32538 (arXiv, 2026-12-19)
- https://arxiv.org/abs/2612.00531 (arXiv, 2026-11-30)
- https://arxiv.org/abs/2610.36833 (arXiv, 2026-10-27)

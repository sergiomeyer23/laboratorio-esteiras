# Resumo da Oficina de IA

Última rodada examinada: 027
Atualizado em: 2027-01-01 21:42:24 (Brasília)

Rodada O027
Produto alvo: Validador Fiscal NF-e/NFS-e

Funcionalidade proposta: Módulo PHP de validação local em lote de XML de NF-e contra o XSD oficial da SEFAZ, extraindo e conferindo a assinatura digital sem chamada a API paga, para escritórios contábeis.

## Problema
- Problema: Escritórios contábeis recebem milhares de XML de NF-e e dependem de APIs pagas (NFE.io, TF Fiscal) para validar, gerando custo recorrente.
- Fonte: https://github.com/horstoeko/invoicesuite — trecho conferido pelo código: "Extensible PHP library for creating, reading and validating electronic invoices such as XRechnung, ZUGFeRD and Factur-X"

## Quem paga
- Quem paga: Escritórios contábeis que recebem milhares de XML de NF-e e precisam validar em lote
- Por que pagaria (hipótese): Evitam custo recorrente com APIs pagas como NFE.io e TF Fiscal para validar assinatura e schema de NF-e
- Alternativa paga: NFE.io Consulta de Notas Fiscais / TF Fiscal API de conformidade fiscal
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://www.tffiscal.com/pt — trecho conferido pelo código: "TF Fiscal oferece a empresas que operam no Brasil plataformas de e-commerce"

## Vantagem
- Alternativa simples: Validar XML de NF-e manualmente ou enviar lote a APIs pagas como NFE.io ou TF Fiscal, gerando custo por consulta.
- Vantagem concreta: Validação offline em lote contra XSD oficial da SEFAZ e verificação de assinatura digital sem chamadas a API paga, reduzindo custo recorrente para escritórios contábeis.
- Maior risco: Manter XSDs e regras da SEFAZ atualizados localmente e garantir extração correta da assinatura digital em volumes altos.

## Viabilidade
- Peça técnica: horstoeko/invoicesuite (https://github.com/horstoeko/invoicesuite)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-31, 49 estrelas
- Execução: local
- Requisitos: PHP, Composer ou PHAR do horstoeko/invoicesuite, extensão openssl do PHP, XSD oficial da SEFAZ baixado localmente
- Menor versão para uma pessoa: Script PHP que carrega o XML de NF-e, valida contra o XSD da SEFAZ local e verifica a assinatura digital via openssl sem chamada a API paga.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 20 XMLs sintéticos de NF-e (10 válidos + 10 inválidos: 5 com erro de schema XSD e 5 com assinatura digital inválida)
- Saída esperada: lista de 20 resultados com status válido/inválido e motivo (erro XSD ou falha de assinatura)
- Métrica: taxa de acerto na classificação offline em lote frente à validação de referência
- Meta de sucesso: acerto >= 95%
- Limite de reprovação: acerto < 80%

## Decisão
Decisão: PENDENTE

- Motivo: O experimento está bem definido com 20 XMLs sintéticos, meta de acerto >= 95% e limite < 80%, permitindo validar a proposta de forma mensurável. (Rebaixado pelo código: sem preço publicado que comprove gasto.)
- Próximo passo verificável: Executar o script PHP com os 20 XMLs sintéticos (10 válidos + 10 inválidos) e registrar a taxa de acerto frente à validação de referência; concluir se acerto >= 95%.

Feito: análise para Validador Fiscal NF-e/NFS-e
Pendente: executar o próximo passo.
Próxima tarefa: Executar o script PHP com os 20 XMLs sintéticos (10 válidos + 10 inválidos) e registrar a taxa de acerto frente à validação de referência; concluir se acerto >= 95%.

## Páginas abertas nesta rodada
- https://github.com/ZUGFeRD/mustangproject (GitHub, 2027-01-01)
- https://github.com/itplr-kosit/xrechnung-testsuite (GitHub, 2026-12-23)
- https://github.com/horstoeko/invoicesuite (GitHub, 2026-12-31)
- https://github.com/Securibox/facturx (GitHub, 2026-12-31)
- https://loja.serpro.gov.br/consulta-nf-e/product/consultanfe (Página web, sem data)
- https://www.tffiscal.com/pt (Página web, sem data)
- https://nfe.io/consulta-nota-fiscal (Página web, sem data)

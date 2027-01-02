Injetado em: 2027-01-02 00:30:59 (Brasília)


=== DIRETRIZ DO JUIZ PARA ESTA RODADA (siga, sem afrouxar as regras da esteira) ===
# Diretrizes do juiz · Oficina de IA

Atualizado em: 2027-01-01 21:59:47 (Brasília), após julgar a entrega O027: AJUSTAR (nota 5/10)
Reprovações seguidas: 0

## Foco da próxima rodada

Propor funcionalidade inédita para o Validador Fiscal NF-e/NFS-e usando peça técnica brasileira (ex.: bibliotecas SPED/NF-e ou padrão SEFAZ) com preço publicado de alternativa paga.

## O que evitar

Usar bibliotecas europeias (XRechnung, ZUGFeRD, Factur-X) para NF-e brasileira, repetir validação genérica de XSD/assinatura (O014/O022) ou omitir preço publicado.

## Pergunta a responder

Qual biblioteca open-source com licença conferida resolve uma dor específica de NF-e/NFS-e no Brasil com alternativa paga de preço público comprovado?

## Motivos do último veredito

- A biblioteca horstoeko/invoicesuite trata faturas europeias (XRechnung, ZUGFeRD, Factur-X), não NF-e/SEFAZ, invalidando a escolha técnica central.
- Fontes desalinhadas: horstoeko/invoicesuite não comprova o problema brasileiro e tffiscal.com/pt cita e-commerce, sem preço publicado para escritórios contábeis.
- Há sobreposição parcial com O014 e O022 na validação local de XSD e assinatura de NF-e, reduzindo a novidade.
- Estrutura da Oficina cumprida: produto alvo válido, licença MIT conferida e experimento claro com métrica, meta e limite.

A régua do juiz (juiz/regras.md) continua valendo integralmente.
=== FIM DA DIRETRIZ DO JUIZ ===

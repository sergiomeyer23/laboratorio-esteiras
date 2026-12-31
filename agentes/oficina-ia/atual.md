# Resumo da Oficina de IA

Última rodada examinada: 022
Atualizado em: 2026-12-31 18:25:34 (Brasília)

Rodada O022
Produto alvo: Validador Fiscal NF-e/NFS-e

Funcionalidade proposta: Validação local em lote de DANFE em PDF/A-3 com XML embutido, conferindo presença de bloco Signature e extração do XML sem envio a serviço externo, para escritórios contábeis de São Paulo.

## Problema
- Problema: Contadores de escritórios contábeis de pequeno porte em São Paulo recebem DANFE em PDF e precisam verificar integridade e presença da assinatura digital sem enviar arquivos a APIs pagas, mas ferramentas online exigem upload e não garantem privacidade dos documentos fiscais.
- Fonte: https://github.com/jasy-pdf/jasy — trecho conferido pelo código: "No account, no upload, nothing leaves your machine."

## Quem paga
- Quem paga: Escritórios contábeis de pequeno porte em São Paulo
- Por que pagaria (hipótese): Precisam validar NF-e em lote sem enviar arquivos a APIs pagas, garantindo privacidade dos documentos fiscais
- Alternativa paga: TribControl — validação fiscal de NF-e em lote contra LC 214/2025 e notas técnicas
- Preço publicado: não apurado
- Fonte: https://tribcontrol.com.br/funcionalidades/validacao-nfe — trecho conferido pelo código: "Envie os arquivos XML das suas NF-e e o TribControl valida todas as notas em lote"

## Vantagem
- Alternativa simples: Hoje contadores abrem o DANFE no navegador e conferem visualmente a assinatura ou enviam o PDF a validadores online que exigem upload, expondo dados fiscais.
- Vantagem concreta: Processamento 100% local em lote, sem upload e sem custo por documento, extraindo o XML embutido e verificando o bloco Signature diretamente no terminal, como o jasy faz sem Java.
- Maior risco: O jasy valida padrões europeus ZUGFeRD e XRechnung, então pode não reconhecer a estrutura específica do DANFE brasileiro e exigir adaptação para ler o XML embutido.

## Viabilidade
- Peça técnica: jasy-pdf/jasy (https://github.com/jasy-pdf/jasy)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-22, 154 estrelas
- Execução: local
- Requisitos: Node.js e npm para instalar @jasy/e-invoice e usar npx @jasy/cli; sem headless browser ou Java
- Menor versão para uma pessoa: Usar o CLI local do jasy para validar PDF/A-3 e extrair o XML embutido, conferindo a presença do bloco Signature sem enviar arquivos a serviço externo
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 20 DANFE em PDF/A-3 sintéticos gerados localmente (10 com XML embutido e bloco Signature válido, 10 sem XML ou com Signature ausente/corrompido), processados em lote pelo CLI do jasy
- Saída esperada: para cada arquivo: status de validação PDF/A-3, presença/ausência do bloco Signature e XML embutido extraído quando disponível
- Métrica: taxa de acerto na classificação de presença/ausência de Signature e extração correta do XML embutido
- Meta de sucesso: acerto >= 90% (18 de 20 arquivos)
- Limite de reprovação: acerto < 75% (15 de 20 arquivos)

## Decisão
Decisão: PENDENTE

- Motivo: A proposta atende a um nicho concreto e pode rodar localmente sem API paga, mas o risco de incompatibilidade do jasy com a estrutura do DANFE brasileiro exige validação empírica antes de recomendar. (Rebaixado pelo código: sem preço publicado que comprove gasto.)
- Próximo passo verificável: Gerar os 20 DANFE em PDF/A-3 sintéticos descritos, executar o CLI do jasy em lote e registrar acerto na classificação de Signature e extração de XML, concluindo o teste quando 18 de 20 arquivos forem classificados corretamente.

Feito: análise para Validador Fiscal NF-e/NFS-e
Pendente: executar o próximo passo.
Próxima tarefa: Gerar os 20 DANFE em PDF/A-3 sintéticos descritos, executar o CLI do jasy em lote e registrar acerto na classificação de Signature e extração de XML, concluindo o teste quando 18 de 20 arquivos forem classificados corretamente.

## Páginas abertas nesta rodada
- https://github.com/ZUGFeRD/mustangproject (GitHub, 2026-12-31)
- https://github.com/jasy-pdf/jasy (GitHub, 2026-12-22)
- https://github.com/itplr-kosit/xrechnung-testsuite (GitHub, 2026-12-23)
- https://github.com/horstoeko/invoicesuite (GitHub, 2026-12-31)
- https://tribcontrol.com.br/funcionalidades/validacao-nfe (Página web, sem data)
- https://www.tffiscal.com/pt/solutions/consulta-nfe.html (Página web, sem data)
- https://aceleraapi.com.br/validador (Página web, sem data)

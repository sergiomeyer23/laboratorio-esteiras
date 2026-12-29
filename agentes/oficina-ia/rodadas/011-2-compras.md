# Rodada O011 · Oficina Compras

Produto alvo: Caixa Fácil MEI
Gerado em: 2026-12-29 00:46:36 (Brasília)

Evidência de gasto:
Na fonte [1], a "Planilha de Controle Financeiro para MEI" do Asaas é oferecida como download gratuito. Não há preço de aquisição ou taxa mensal publicada; a alternativa simples custa R$ 0,00 (gratuita). Outras fontes listadas (GitHubs [2] a [5]) apresentam repositórios de sistemas open-source, mas sem preço de licença comercial explícito; o cenário de "alternativa simples" permanece como a planilha gratuita do Asaas, amplamente usada por milhares de MEI conforme o trecho da fonte [1].

Comparação com alternativa simples:
A planilha do Asaas (fonte [1]) permite organizar entradas/saídas, separar contas PF/PJ e facilitar o Relatório Mensal, sendo suficiente para controles básicos. Sistemas GitHub [2] a [5] exigem instalação técnica (Next.js, Python, TypeScript), inviabilizando uso imediato por MEI sem equipe de TI.

Estimação do custo real de adoção desde o Dia 0:
Custo humano: tempo de importação de histórico de vendas e cadastro de prazos de fornecedor no novo sistema. Para um MEI, esse período pode variar de 4 a 8 horas (preparação de dados, mapeamento de SKU, testes de inserção). Custo financeiro: R$ 0,00 para a planilha gratuita; caso optasse por uma solução paga não listada nas fontes, o valor não seria considerado.

Principal motivo para não usar/pagar:
A planilha gratuita do Asaas (fonte [1]) já resolve o problema de controle financeiro básico sem custo de aquisição nem curva de aprendizado técnica. Qualquer nova funcionalidade teria que superar a zero-custo e a familiaridade instantânea da planilha Excel/Google Sheets, que já é o "padrão ouro" de adoção para este público.

Objeção concreta à Bancada:
A adoção de qualquer nova funcionalidade depende de provar ganho tangível frente à planilha gratuita do Asaas (fonte [1]), que já é utilizada por milhares de MEI sem custo. A dependência de cadastro manual de históricos e prazos em novo sistema, somada ao tempo humano estimado de 4 a 8 horas no Dia 0, configura desvantagem concreta se o benefício não for quantificável em redução de faltas ou ganho de tempo operacional superior ao tempo de digitação manual atual.

Feito: O009 "Reposição de Estoque" definido com alerta automático semanal por SKU usando modelo LightGBM treinado com histórico do GestãoClick.
Pendente: Validar se o modelo LightGBM consegue prever antecipadamente o risco de falta com base no histórico real de vendas e prazos de fornecedor do MEI, evitando a dependência de planilhas manuais.
Próxima tarefa: Testar a funcionalidade O009 em ambiente controlado comparando alertas gerados contra rotina atual de digitação manual no Excel.


## Páginas abertas nesta rodada
- https://materiais.asaas.com/planilha-controle-financeiro-para-mei
- https://github.com/GabrielLeandroSilva/consulta-sim
- https://github.com/brunosansou/controle-de-loja
- https://github.com/EDY075/EDY-Enterprise
- https://github.com/Felipesemprerei/sistema-caixa-python

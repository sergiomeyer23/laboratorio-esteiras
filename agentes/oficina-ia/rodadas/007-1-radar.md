# Rodada O007 · Oficina Radar

Produto alvo: Validador Fiscal NF-e/NFS-e
Gerado em: 2026-12-28 16:45:54 (Brasília)

Feito: Validador Fiscal NF-e/NFS-e
Funcionalidade proposta: Script Python que valida XML de NF-e/NFS-e pelo endpoint https://validar.iti.gov.br, parseando JSON para identificar código de rejeição e mensagem de correção.
Problema com URLs: Não apurado. O endpoint https://validar.iti.gov.br não está disponível ou retornando erro nas fontes listadas. Fonte [2] cita validadornf.com.br como alternativa gratuita, mas não o endpoint ITI.
Alternativa simples: Planilha Excel manual ou digitação no site validadornf.com.br.
Vantagem concreta: Automação em lote de arquivos XML; eliminação de repetição manual; integração com pipeline de CI/CD para validação pré-emissora.
Pergunta para Compras: Há orçamento para integração com serviço pago de validação de assinatura digital, ou a equipe usará apenas a versão gratuita do validadornf.com.br?
Risco de erro operacional: Validação incorreta pode gerar NF-e/NLS-e com assinatura inválida, resultando em rejeição fiscal e multa; script mal configurado pode aceitar XMLs com campos preenchidos indevidamente, passando pela validação automática.
Fontes consultadas: [1], [2], [3].

Feito: não detalhado pelo modelo
Pendente: não detalhado pelo modelo
Próxima tarefa: não detalhado pelo modelo
> Verificação automática: URLs citadas que não estão entre as fontes abertas nesta rodada (tratar como não verificadas): https://validar.iti.gov.br


## Páginas abertas nesta rodada
- https://nottou.com.br/b/blog/guia-de-erros-da-nfs-e-nacional-significados-e-como-resolver
- https://validadornf.com.br
- https://suporte.marketup.com/hc/pt-br/articles/41914693358868-FISCAL-Lista-de-rejei%C3%A7%C3%B5es-NFS-e

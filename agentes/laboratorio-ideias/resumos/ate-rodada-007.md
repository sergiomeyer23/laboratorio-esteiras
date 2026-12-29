# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 007
Atualizado em: 2026-12-28 08:03:07 (Brasília)

## O que aprendemos

- Licenças não declaradas inibem uso comercial; projetos sem licença clara são excluídos do ranking.
- Modelos quantizados INT4 mostram degradação de accuracy em sotaques regionais brasileiros.
- Dependência da qualidade do texto de entrada afeta classificação de documentos em português.
- Testes offline com datasets locais validam compliance LGPD para processamento de notas fiscais.

## Melhores ideias até agora (até 5, com nota, quem paga e o que falta provar)

1. **nampara-ai/librarian** | Nota 8 | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada
2. **tinyasr** | Nota 8 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4
3. **RavioleLabs/invoice-fixtures** | Nota 8 | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz)
4. **patrick-john02/Document-Intelligence-MCP** | Nota 7 | Desenvolvedores de sistemas de PDV e empresas que digitalizam notas fiscais | 4 semanas | Precisão de OCR em documentos fiscais brasileiros
5. **openamer/openamer** | Nota 7 | Pequenos varejos (análise de vendas/estoque) | não apurado | performance de queries vetoriais em hardware de entrada sob carga

## Becos sem saída

- projetos com licença não declarada impedem uso comercial direto (ex.: LedgerLens, DataBricks_project)
- modelos treinados apenas em layouts internacionais falham em replicar padrões fiscais brasileiros (códigos de barra, Sefaz)
- adaptação de modelos para português brasileiro não indicada em fontes originais (ex.: lecta-live-subtitles)
- performance de queries vetoriais em hardware entry-level sob carga de faturamento ainda não medida

## Erros da equipe

- não validar licenças antes de citar ideias como "melhores", resultando em excluções posteriores
- subestimar complexidade de dados sintéticos para replicar burocracia fiscal brasileira
- ignorar degradação de accuracy em sotaques regionais ao usar quantização INT4 em modelos de ASR

## Para onde ir agora

- validar ajuste fino de modelos em documentos jurídicos e fiscais brasileiros usando datasets locais
- testar execução de operator-autopilot em distribuições Linux de baixo custo (ex.: Raspberry Pi 5)
- medir consumo de memória e CPU de tinyasr em hardware entry-level com carga de faturamento

## Pistas novas

- https://github.com/vsokoltsov/invoices-ocr
- https://github.com/AnvishaAJawanjal/LedgerLens
- https://github.com/dkaraush/tinyasr
- https://github.com/stanislav-petryashov/titron
- https://github.com/RavioleLabs/invoice-fixtures
- https://github.com/nampara-ai/librarian

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

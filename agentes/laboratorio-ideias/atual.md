# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 020
Atualizado em: 2026-12-29 21:35:08 (Brasília)

## O que aprendemos
- Licenças não declaradas são o principal bloqueio para uso comercial no Brasil; 100% das ideias da rodada 020 foram impedidas por falta de licença GitHub declarada.
- Modelos locais (clanker-mind, tinyasr) mostram viabilidade para PMEs que buscam privacidade e economia, mas exigem ajuste fino para hardware brasileiro.
- Automação de CI/CD com BadgerPilot provou nota alta (8) com configuração local, dispensando custos de SaaS.

## Melhores ideias até agora
1. aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários
2. talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes
3. BadgerPilot (habanada/BadgerPilot) | 8 | empresa/ferramenta de dev | 8 | configuração complexa de pipelines
4. clanker-mind | 8 | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos
5. tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4

## Becos sem saída
- Ideias com licença GPL-3.0 (SLM wellmanifest, SLM TimoKruth) impedem uso comercial fechado sem liberar alterações.
- Projetos sem licença declarada (rodada 020) não podem ser utilizados comercialmente no Brasil, independentemente da nota técnica.
- Variabilidade de desempenho em hardware brasileiro (lschaffer/tealkit) gera experiência inconsistente para usuários finais.

## Erros da equipe
- Não validar licenças GitHub antes de atribuir notas altas, resultando em ideias "fora do ranking" por falta de declaração.
- Subestimar a curva de integração para não-tecnicos em projetos de memória local-first (hoso-jpn/knowledge-memory-oss).
- Ignorar dependência de API keys de concorrentes em soluções que prometem autonomia total.

## Para onde ir agora
- Focar em projetos com licenças MIT e Apache-2.0 para garantir viabilidade comercial imediata.
- Desenvolver protocolos de teste em hardware brasileiro (8GB RAM, CPUs i5) para validar precisão de modelos quantizados.
- Mapear necessidades operacionais específicas de PMEs brasileiras para criar casos de uso direcionados, evitando ferramentas genéricas.

## Pistas novas
- Buscar por projetos de OCR com licença MIT voltados especificamente para notas fiscais brasileiras (Sefaz/CNPJ).
- Investigar frameworks de agendamento de tarefas locais que utilizem named pipes sem dependência de tokens externos.
- Testar execução de modelos SLM em dispositivos Raspberry Pi 5 para validar custo-benefício em ambientes com restrição de hardware.

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador

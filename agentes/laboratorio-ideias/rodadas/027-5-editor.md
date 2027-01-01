# Rodada 027 · Laboratório de Ideias

Tema: modelos pequenos rodando em computador comum
Gerado em: 2026-12-31 21:27:51 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 14

Proposta: Serviço local que converte fotos de provas e apostilas com fórmulas em Markdown para professores de cursinho brasileiros.

## Problema
- Problema: Professores de matemática e física em cursinhos brasileiros perdem tempo redigitando fórmulas e tabelas de imagens de provas e apostilas.
- Fonte: https://github.com/breezedeus/Pix2Text — trecho conferido pelo código: "A free alternative to Mathpix, empowering seamless conversion of visual content into text-based representations."

## Quem paga
- Quem paga: professores de matemática e física de cursinhos preparatórios brasileiros (ENEM e vestibulares) que digitalizam provas e apostilas
- Por que pagaria (hipótese): para economizar tempo redigitando fórmulas e tabelas em LaTeX/Markdown ao converter fotos de provas e apostilas
- Alternativa paga: ChatGPT Business (OpenAI), usado como serviço pago de IA para tarefas de produtividade
- Preço publicado: US$ 20/mês com cobrança anual (US$ 25/mês com cobrança mensal) — licença padrão
- Fonte: https://openai.com/pt-BR/business/pricing — trecho conferido pelo código: "Licença padrão US$ 20 / mês Ideal para o trabalho do dia a dia US$ 20/mês com cobrança anual."

## Vantagem
- Alternativa simples: Professores redigitam fórmulas e tabelas manualmente ou enviam imagens para serviços pagos como Mathpix e ChatGPT, com custo por uso e envio de material para a nuvem.
- Vantagem concreta: Pix2Text roda localmente em computador comum com modelos pequenos, convertendo imagens de provas em Markdown com fórmulas LaTeX sem API paga e sem enviar dados para terceiros.
- Maior risco: A precisão pode cair em fórmulas manuscritas ou layouts complexos, e a instalação local exige conhecimento técnico; o serviço online oficial cobre apenas chinês simplificado e inglês.

## Viabilidade
- Peça técnica: breezedeus/Pix2Text (https://github.com/breezedeus/Pix2Text)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-23, 3311 estrelas
- Execução: misto
- Requisitos: Python3 com Pix2Text e modelos small locais para layout, tabelas, fórmulas e texto; a versão VLM opcional usa modelos fechados via interface VLM/LiteLLM.
- Menor versão para uma pessoa: A menor versão recebe uma foto de prova ou apostila e gera Markdown com texto, tabelas e fórmulas usando os modelos small locais do Pix2Text.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 30 imagens públicas de páginas de provas de matemática (ENEM/vestibulares) com fórmulas e tabelas, usadas como entrada de teste.
- Saída esperada: Arquivos Markdown locais com texto, tabelas e fórmulas em LaTeX gerados pelo Pix2Text.
- Métrica: Acurácia de fórmulas LaTeX extraídas por página em comparação com gabarito manual.
- Meta de sucesso: Pelo menos 85% das fórmulas reconhecidas corretamente em pelo menos 25 das 30 imagens.
- Limite de reprovação: Menos de 60% das fórmulas reconhecidas corretamente em mais de 10 das 30 imagens.

## Decisão
Decisão: SEGUIR

- Motivo: Professores de cursinho perdem tempo redigitando fórmulas de provas e apostilas, e a alternativa paga (ChatGPT Business) custa US$20/mês; Pix2Text roda localmente em computador comum sem API paga.
- Próximo passo verificável: Instalar Pix2Text localmente e processar 30 imagens públicas de provas de matemática (ENEM/vestibulares) com fórmulas e tabelas, gerando Markdown com LaTeX e medindo a acurácia contra gabarito manual; concluir se pelo menos 85% das fórmulas são reconhecidas corretamente em 25 das 30 imagens.

Nota interna: 9/10

IDEIAS:
breezedeus/Pix2Text | 9 | professores de matemática e física de cursinhos preparatórios brasileiros (ENEM e vestibulares) que digitalizam provas e apostilas | 4 | A precisão pode cair em fórmulas manuscritas ou layouts complexos, e a instalação local exige conhecimento técnico; o serviço online oficial cobre apenas chinês simplificado e inglês.

Feito: análise de breezedeus/Pix2Text
Pendente: executar o próximo passo.
Próxima tarefa: Instalar Pix2Text localmente e processar 30 imagens públicas de provas de matemática (ENEM/vestibulares) com fórmulas e tabelas, gerando Markdown com LaTeX e medindo a acurácia contra gabarito manual; concluir se pelo menos 85% das fórmulas são reconhecidas corretamente em 25 das 30 imagens.

## Páginas abertas nesta rodada
- https://github.com/microsoft/PhiCookBook (GitHub, 2026-12-24)
- https://github.com/breezedeus/Pix2Text (GitHub, 2026-08-23)
- https://github.com/DLYuanGod/TinyGPT-V (GitHub, 2026-02-05)
- https://github.com/shubham0204/SmolChat-Android (GitHub, 2026-12-23)
- https://openai.com/pt-BR/business/pricing (Página web, sem data)

#!/usr/bin/env python3
"""Gera PAINEL.md e agentes/<esteira>/README.md a partir do estado. Pode rodar no Actions e no juiz."""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import juiz

BASE = juiz.BASE
LIMITE_MINUTOS = 1400  # 70% da cota mensal assumida de 2.000 minutos
HORARIOS = "08h17, 12h17, 16h17 e 20h17"
GERAL = ("Aderência ao tema, fontes reais abertas na rodada, aplicabilidade ao Brasil por uma pessoa sozinha, "
         "licença conferida, evidência de quem paga, achado concreto e sem repetição.")
INFO = {
    "laboratorio": dict(
        missao="Encontrar projetos de IA que uma pessoa sozinha, com pouco dinheiro e computador comum, consiga transformar em produto no Brasil.",
        etapas=["Caçador: escolhe até 3 achados em GitHub, Hacker News, arXiv, Hugging Face e web.", "Mercado: quem pagaria, dor e concorrentes.",
                "Viabilidade: menor versão vendável, prazo e risco técnico.", "Crítico: tenta derrubar as ideias e dá nota de 0 a 10.",
                "Editor: fecha a rodada.", "Engenheiro: reconfere licenças e grava a ordem para a equipe; depois o resumo é atualizado."],
        regua=GERAL, extras=[("ranking.md", "ranking das ideias"), ("ordens.md", "ordem vigente do Engenheiro"), ("ordens/", "histórico de ordens"),
                             ("resumos/", "histórico de resumos"), ("ja-vistas.md", "ideias já vistas"), ("pistas.md", "pistas de busca")]),
    "dores": dict(
        missao="Levantar dores pagas e concretas de pequenos negócios brasileiros: tarefas manuais repetitivas ou funções ausentes em programas pagos.",
        etapas=["Escolhe o próximo público da fila.", "Busca páginas públicas sobre tarefas manuais e retrabalho.", "Lista até 2 dores com fonte, ou encerra sem novidade."],
        regua=GERAL, extras=[]),
    "oficina": dict(
        missao="Propor uma funcionalidade testável por rodada para um dos 5 produtos: Caixa Fácil MEI, Validador Fiscal NF-e/NFS-e, Ditado Técnico, Reposição de Estoque e Mercavel.",
        etapas=["Triagem pelo código: repositórios com licença e no tema do produto.", "Problema e funcionalidade proposta.", "Evidência de gasto e vantagem.", "Implementação e experimento com métrica, meta e limite.", "Decisão: recomendar teste, pendente ou descartar."],
        regua=GERAL + " Além disso: ligação a um dos 5 produtos e experimento com métrica, meta e limite de reprovação.",
        extras=[("vistas.md", "funcionalidades já propostas"), ("resumos/", "histórico de resumos")]),
    "arbitro": dict(
        missao="Comparar a entrega mais recente do Laboratório de Ideias com a da Oficina de IA, pela mesma régua de 0 a 5.",
        etapas=["Confere se os dois lados têm entrega nova.", "Reabre parte das fontes citadas.", "Dá nota ponto a ponto; o código soma e atualiza o placar."],
        regua=GERAL + " Além disso: mesma régua para os dois lados, justificativa ponto a ponto e resultado coerente com as notas.",
        extras=[("placar.md", "placar da disputa")]),
    "universidade": dict(
        missao="Selecionar artigos científicos abertos nos três temas do refoco (agentes e multiagentes; RAG local barato; modelos pequenos e provedores gratuitos) e traduzi-los em prática.",
        etapas=["Triagem: escolhe um artigo aberto.", "Método: conjunto de teste, métrica, referência e risco de contaminação.", "Aplicação: tarefa prática no Brasil.", "Parecer: APTO ou DESCARTADO."],
        regua="Régua própria para artigos: aderência e fontes, resultado mensurável, método reproduzível, risco de contaminação e tarefa prática no Brasil. Licença comercial e quem paga não são exigidos.",
        extras=[("indice.md", "índice das rodadas")]),
    "observatorio": dict(
        missao="Acompanhar sinais e tendências nos três temas do refoco e avaliar se fazem sentido no Brasil.",
        etapas=["Sinais: mudança mensurável fora do Brasil.", "Série: a tendência é consistente?", "Ponte: condições de adoção no Brasil.", "Contraprova: equivalentes brasileiros.", "Direção: APTO ou DESCARTADO para teste."],
        regua=GERAL, extras=[("indice.md", "índice das rodadas")]),
    "garimpo": dict(
        missao="Descobrir repositórios públicos pouco visíveis (menos de 500 estrelas) nos três temas do refoco.",
        etapas=["Descoberta.", "Licença.", "Atividade.", "Compatibilidade com computador comum.", "Curadoria: APTO para estudo ou DESCARTADO."],
        regua=GERAL, extras=[("indice.md", "índice das rodadas")]),
}

def cadencia(k):
    if k == "dores":
        return "2 vezes por dia (08h17 e 16h17)"
    if k == "arbitro":
        return "4 vezes por dia, logo após a Oficina"
    return f"4 vezes por dia ({HORARIOS})"

def cel(x):
    return str(x if x not in (None, "") else "-").replace("|", "/").replace("\n", " ")

def vereditos():
    out = []
    for l in juiz.read(os.path.join(juiz.JUIZ, "vereditos.jsonl")).splitlines():
        try:
            out.append(json.loads(l))
        except Exception:
            pass
    return out

def link_veredito(r):
    eid = "".join(c for c in str(r["entrega"]) if c.isalnum() or c in "_-")
    fs = sorted(glob.glob(os.path.join(juiz.VEREDITOS, f"{r['esteira']}-{eid}-*.md")))
    for f in fs:
        if r["quando"] in juiz.read(f):
            return os.path.basename(f)
    return os.path.basename(fs[-1]) if fs else None

def situacao(st):
    if st.get("pausada"):
        return "PAUSADA pelo juiz"
    return "troca obrigatória" if st.get("reprovacoes_seguidas", 0) >= 2 else "ativa"

def entregas(k):
    fs = sorted(glob.glob(os.path.join(BASE, juiz.DIRS[k], "rodadas", "*.md")))
    if k in ("laboratorio", "oficina"):
        return len({os.path.basename(f)[:3] for f in fs})
    return len(fs)

def atualizar():
    ex = juiz.jload(os.path.join(BASE, "estado", "execucoes.json"), {})
    e = juiz.estado()
    fila = juiz.jload(os.path.join(BASE, "estado", "fila-juiz.json"), [])
    vs = vereditos()
    mes = juiz.now().strftime("%Y-%m")
    uso = juiz.jload(os.path.join(BASE, "estado", "uso-actions.json"), {}).get(mes, 0)
    L = ["# Painel do Laboratório", "", f"Atualizado em: {juiz.ts()} (Brasília)", "",
         f"As esteiras rodam no GitHub Actions com o FreeAI (beam-contributor, com glyph-cluster de reserva). Ciclos diários às {HORARIOS} (Brasília).",
         f"Uso estimado do Actions em {mes}: {uso} de {LIMITE_MINUTOS} minutos reservados.", "",
         "| Esteira | Situação | Última execução | Resultado | Detalhe | Entregas | Último veredito | Nota | Na fila do juiz |",
         "|---|---|---|---|---|---|---|---|---|"]
    motivos, alertas = [], []
    for k, nome in juiz.NOMES.items():
        d = juiz.DIRS[k]
        st = juiz.estado_esteira(e, k)
        u = st.get("ultimo") or {}
        x = ex.get(k, {})
        pend = sum(1 for i in fila if i["esteira"] == k and i["entrega"] not in e["julgadas"].get(k, []))
        ver = f"{u['entrega']} {u['veredito']}" if u else "sem veredito"
        nota = f"{u['nota']}/10" if u.get("nota") is not None else "-"
        L.append(f"| [{nome}]({d}/) | {situacao(st)} | {cel(x.get('quando'))} | {cel(x.get('resultado'))} | {cel(x.get('detalhe'))} | {entregas(k)} | {ver} | {nota} | {pend} |")
        if u.get("motivo"):
            motivos.append(f"- **{nome}**: {u['motivo']} ([resumo]({d}/atual.md), [diretriz]({d}/diretriz.md))")
        if st.get("pausada"):
            alertas.append(f"- **{nome} pausada** após {st['reprovacoes_seguidas']} reprovações seguidas. Para retomar, edite [{d}/diretriz.md]({d}/diretriz.md).")
        # README da esteira
        i = INFO[k]
        A = [f"# {nome}", "", "[Voltar ao painel](../../PAINEL.md)", "", "## Missão", "", i["missao"], "", "## Etapas", ""]
        A += [f"{n}. {t}" for n, t in enumerate(i["etapas"], 1)]
        A += ["", "## Cadência", "", f"{cadencia(k)}, horário de Brasília.", "",
              f"Situação: {situacao(st)}. Última execução: {cel(x.get('quando'))}, {cel(x.get('resultado'))} ({cel(x.get('detalhe'))}).", "",
              "## Régua aplicada pelo juiz", "", i["regua"], "", "Texto completo em [juiz/regras.md](../../juiz/regras.md).", "",
              "## Onde ler", "", "- [atual.md](atual.md): resumo atual", "- [diretriz.md](diretriz.md): diretriz vigente do juiz",
              f"- [rodadas/](rodadas/): {entregas(k)} entrega(s)"]
        A += [f"- [{a}]({a}): {b}" for a, b in i["extras"] if os.path.exists(os.path.join(BASE, d, a))]
        if os.path.isdir(os.path.join(BASE, d, "descartes")):
            A.append("- [descartes/](descartes/): testes iniciais descartados, fora do histórico válido")
        A += ["", "## Últimos vereditos do juiz", ""]
        meus = [v for v in vs if v["esteira"] == k][-5:][::-1]
        if meus:
            A += ["| Quando | Entrega | Veredito | Nota | Motivo principal |", "|---|---|---|---|---|"]
            for v in meus:
                f = link_veredito(v)
                ent = f"[{v['entrega']}](../../juiz/vereditos/{f})" if f else v["entrega"]
                A.append(f"| {v['quando']} | {ent} | {v['veredito']} | {cel(v.get('nota'))} | {cel((v.get('motivos') or [''])[0])} |")
        else:
            A.append("Nenhuma entrega julgada até agora.")
        juiz.write(os.path.join(BASE, d, "README.md"), "\n".join(A) + "\n")
    if alertas:
        L += ["", "## Alertas", ""] + alertas
    L += ["", "## Motivo do último veredito", ""] + (motivos or ["Nenhum."])
    L += ["", "## Juiz", "", "[Placar do juiz](juiz/placar.md) · [Régua](juiz/regras.md) · [Vereditos](juiz/vereditos/)", "",
          "Fora do ciclo (pausados por decisão aprovada): Estúdio Orgânico, Termômetro, Incubadora.", ""]
    juiz.write(os.path.join(BASE, "PAINEL.md"), "\n".join(L))

if __name__ == "__main__":
    atualizar()

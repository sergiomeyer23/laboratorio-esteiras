#!/usr/bin/env bash
# Vigia dos ciclos agendados das esteiras.
# O schedule do GitHub continua sendo o disparo primário. Este vigia só age como reserva:
# para o horário previsto mais recente (08h17 e 16h17 = completo; 12h17 e 20h17 = reduzido, BRT),
# se já passaram 25 minutos e não existe nenhum run do workflow criado desde esse horário,
# e nenhum run está em andamento, dispara: gh workflow run esteiras.yml -f alvo=<completo|reduzido>.
# Nunca dispara duas vezes para o mesmo horário (registro local) e nunca dispara se a consulta falhar.
# Uso: bash codigo/vigia.sh [--simular]
#   --simular        decide e registra, mas não dispara nada.
#   VIGIA_AGORA      horário forçado para teste, ex.: "2026-12-29 16:50" (interpretado em BRT).
#   VIGIA_RUNS_JSON  arquivo JSON com runs simulados (só vale com --simular).
# Log e registro ficam fora do repositório, na pasta acima dele (ou em VIGIA_DIR).
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
REPO_SLUG="${VIGIA_REPO:-sergiomeyer23/laboratorio-esteiras}"
WF="esteiras.yml"
DIR="${VIGIA_DIR:-$(cd .. && pwd)}"
LOG="$DIR/vigia.log"
FEITOS="$DIR/vigia-disparos.txt"
CARENCIA=$((25 * 60))
SIM=0
[ "${1:-}" = "--simular" ] && SIM=1
export TZ=America/Sao_Paulo
mkdir -p "$DIR"
touch "$FEITOS"
TAG=""; [ $SIM -eq 1 ] && TAG=" [simulação]"

reg() { echo "[$(date '+%F %T') BRT]$TAG $*" >> "$LOG"; }

if [ -n "${VIGIA_AGORA:-}" ]; then
  AGORA=$(date -d "$VIGIA_AGORA" +%s) || { reg "horário forçado inválido"; exit 2; }
else
  AGORA=$(date +%s)
fi

# Horário previsto mais recente que já passou.
DIA=$(date -d "@$AGORA" +%F)
SLOT=0; ALVO=""; ROTULO=""
for d in "$DIA" "$(date -d "$DIA -1 day" +%F)"; do
  for par in "20:17 reduzido" "16:17 completo" "12:17 reduzido" "08:17 completo"; do
    set -- $par
    t=$(date -d "$d $1" +%s)
    if [ "$t" -le "$AGORA" ]; then SLOT=$t; ALVO=$2; ROTULO="$d $1"; break 2; fi
  done
done
[ "$SLOT" -eq 0 ] && { reg "nenhum horário previsto encontrado"; exit 2; }

if [ $((AGORA - SLOT)) -lt "$CARENCIA" ]; then
  reg "previsto $ROTULO ($ALVO): dentro dos 25 min de tolerância; nada a fazer"
  exit 0
fi

if grep -qx "$SLOT" "$FEITOS"; then
  reg "previsto $ROTULO ($ALVO): o vigia já disparou este horário antes; nada a fazer"
  exit 0
fi

if [ -n "${VIGIA_RUNS_JSON:-}" ] && [ $SIM -eq 1 ]; then
  RUNS=$(cat "$VIGIA_RUNS_JSON")
else
  if ! RUNS=$(gh run list -R "$REPO_SLUG" --workflow "$WF" --limit 50 --json databaseId,event,status,createdAt 2>&1); then
    reg "previsto $ROTULO ($ALVO): falha ao consultar os runs; nada disparado por segurança"
    exit 1
  fi
fi

DECISAO=$(printf '%s' "$RUNS" | SLOT="$SLOT" python3 -c '
import json, os, sys
from datetime import datetime
slot = int(os.environ["SLOT"])
try:
    runs = json.load(sys.stdin)
except Exception:
    print("erro"); sys.exit()
ativos = {"queued", "in_progress", "waiting", "pending", "requested"}
for r in runs:
    if r.get("status") in ativos:
        print("andamento %s %s" % (r.get("databaseId"), r.get("status"))); sys.exit()
for r in runs:
    c = datetime.fromisoformat(r["createdAt"].replace("Z", "+00:00")).timestamp()
    if c >= slot:
        print("existe %s %s %s" % (r.get("databaseId"), r.get("event"), r.get("createdAt"))); sys.exit()
print("faltou")
')

case "$DECISAO" in
  erro*) reg "previsto $ROTULO ($ALVO): resposta de runs ilegível; nada disparado por segurança"; exit 1 ;;
  andamento*) reg "previsto $ROTULO ($ALVO): há run em andamento (${DECISAO#andamento }); nada a fazer"; exit 0 ;;
  existe*) reg "previsto $ROTULO ($ALVO): já existe run desde o horário (${DECISAO#existe }); nada a fazer"; exit 0 ;;
  faltou) ;;
  *) reg "previsto $ROTULO ($ALVO): decisão desconhecida; nada disparado"; exit 1 ;;
esac

if [ $SIM -eq 1 ]; then
  reg "previsto $ROTULO ($ALVO): nenhum run desde o horário; DISPARARIA gh workflow run $WF -f alvo=$ALVO (simulação, nada disparado)"
  exit 0
fi

# Marca antes de disparar para nunca repetir o mesmo horário, mesmo se a resposta falhar.
echo "$SLOT" >> "$FEITOS"
if gh workflow run "$WF" -R "$REPO_SLUG" -f alvo="$ALVO" >/dev/null 2>&1; then
  reg "previsto $ROTULO ($ALVO): nenhum run desde o horário; disparado workflow_dispatch alvo=$ALVO"
else
  reg "previsto $ROTULO ($ALVO): nenhum run desde o horário; tentativa de disparo falhou (não será repetida neste horário)"
  exit 1
fi

#!/usr/bin/env bash
# Juiz em loop: git pull -> julga a fila com o Gemini Neon -> git push.
# Uso: bash codigo/juiz-daemon.sh [--uma-vez]
cd "$(dirname "$0")/.." || exit 1
export PYTHONDONTWRITEBYTECODE=1 JUIZ_ECHO=1
export JUIZ_LOG="${JUIZ_LOG:-$PWD/juiz-daemon.log}"
INTERVALO="${JUIZ_INTERVALO:-600}"
BR="$(git rev-parse --abbrev-ref HEAD)"
agora() { TZ=America/Sao_Paulo date '+%F %T'; }
ciclo() {
  if [ -n "$(git status --porcelain)" ] || [ -n "$(git rev-list "origin/$BR..HEAD")" ]; then
    bash codigo/sincronizar.sh "juiz: envio pendente" || return 1
  fi
  git pull -q --rebase origin "$BR" || return 1
  python3 codigo/juiz.py --fila >/dev/null; rc=$?
  if [ -n "$(git status --porcelain)" ]; then
    bash codigo/sincronizar.sh "juiz: vereditos de $(TZ=America/Sao_Paulo date '+%d/%m %H:%M')" || return 1
  fi
  return $rc
}
if [ "${1:-}" = "--uma-vez" ]; then ciclo; exit $?; fi
echo $$ > juiz-daemon.pid
echo "[$(agora) BRT] juiz em loop iniciado (PID $$)" >> "$JUIZ_LOG"
espera=$INTERVALO
while true; do
  # Vigia: se o horário agendado passou há mais de 25 min sem nenhum run, dispara o ciclo (reserva ao schedule).
  bash codigo/vigia.sh || echo "[$(agora) BRT] vigia terminou com erro" >> "$JUIZ_LOG"
  ciclo; rc=$?
  if [ $rc -eq 0 ]; then espera=$INTERVALO
  else
    espera=$(( espera * 2 )); [ $espera -gt 7200 ] && espera=7200
    echo "[$(agora) BRT] ciclo falhou ($rc); nova tentativa em ${espera}s" >> "$JUIZ_LOG"
  fi
  sleep "$espera"
done

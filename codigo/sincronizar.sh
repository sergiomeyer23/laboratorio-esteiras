#!/usr/bin/env bash
# Commita e envia as mudanças. Se o outro lado publicou antes, faz pull --rebase e regenera o painel.
set -euo pipefail
MSG="${1:-atualização}"
cd "$(dirname "$0")/.."
BR="$(git rev-parse --abbrev-ref HEAD)"
export PYTHONDONTWRITEBYTECODE=1
python3 codigo/painel.py
git add -A
if ! git diff --cached --quiet; then git commit -q -m "$MSG"; fi
for i in 1 2 3 4 5; do
  # Produtor e juiz escrevem em arquivos diferentes; só os arquivos derivados (painel) podem coincidir.
  if ! git pull -q --rebase -X theirs origin "$BR"; then
    git rebase --abort || true
    echo "rebase falhou (tentativa $i)"; sleep $((i*5)); continue
  fi
  if [ -n "$(git rev-list "origin/$BR..HEAD")" ]; then
    python3 codigo/painel.py
    git add -A
    git diff --cached --quiet || git commit -q --amend --no-edit
  fi
  if git push -q origin "HEAD:$BR"; then echo "sincronizado"; exit 0; fi
  sleep $((i*5))
done
echo "não foi possível enviar"; exit 1

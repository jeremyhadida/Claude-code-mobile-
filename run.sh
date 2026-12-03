#!/usr/bin/env bash
# Lance le tableau de bord avec les secrets injectés par Doppler si disponible,
# sinon avec le fichier .env local (chargé par app.py).
set -euo pipefail
cd "$(dirname "$0")"
if command -v doppler >/dev/null 2>&1 && doppler configure get token --plain >/dev/null 2>&1; then
  exec doppler run -- python app.py
else
  echo "Doppler non configuré : utilisation du .env local (s'il existe)."
  exec python app.py
fi

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
echo "Verificando login de GitHub..."
if ! gh auth status >/dev/null 2>&1; then
  echo "Ejecuta primero: gh auth login (toma 30s) y vuelve a correr este script."
  exit 1
fi
gh repo create lichtenberg-es-eval --public --source=. --remote=origin --push   --description "Open-source Spanish Clinical Psychiatry, Pharmacovigilance & NOM-035 Safety Evaluation Benchmark for LLMs"
echo "LISTO! Pega la URL de tu repo en Google TRC, Modal ($10k), Lambda ($5k), Mercor y Alignerr."

#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-all}"
SKILL_NAME="cs-paper-writing"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="${SCRIPT_DIR}/${SKILL_NAME}"

install_to() {
  local dest_root="$1"
  local dest="${dest_root}/${SKILL_NAME}"
  mkdir -p "${dest_root}"
  rm -rf "${dest}"
  cp -R "${SRC_DIR}" "${dest}"
  echo "[OK] Installed ${SKILL_NAME} -> ${dest}"
}

case "${TARGET}" in
  agents)
    install_to "${HOME}/.agents/skills"
    ;;
  claude)
    install_to "${HOME}/.claude/skills"
    ;;
  all)
    install_to "${HOME}/.agents/skills"
    install_to "${HOME}/.claude/skills"
    ;;
  *)
    echo "Usage: $0 [agents|claude|all]" >&2
    exit 1
    ;;
esac

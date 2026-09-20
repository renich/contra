#!/usr/bin/bash
set -euo pipefail
IFS=$'\n\t'

# contra-community.bash - Wrapper for Contra Community CLI operations

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly SCRIPT_DIR
PYTHON_CLI="${SCRIPT_DIR}/contra-community.py"
readonly PYTHON_CLI

usage() {
   cat << 'USG'
Usage: contra-community.bash <command> [options]

Commands:
  post    Publish a new community post
  get     Inspect an existing community post by slug

Examples:
  contra-community.bash post --file docs/dispatch.txt --image assets/banners/hero.jpg --tags devops,sre
  contra-community.bash get xTdaMev8
USG
   exit 1
}

main() {
   if [[ $# -eq 0 ]]; then
      usage
   fi

   if [[ ! -f "${PYTHON_CLI}" ]]; then
      echo "Error: Python CLI not found at ${PYTHON_CLI}" >&2
      exit 1
   fi

   python3 "${PYTHON_CLI}" "$@"
}

main "$@"

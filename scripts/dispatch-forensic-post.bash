#!/usr/bin/bash
set -euo pipefail
IFS=$'\n\t'

# dispatch-forensic-post.bash - CLI wrapper for forensic community post dispatcher

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly SCRIPT_DIR
PYTHON_CLI="${SCRIPT_DIR}/dispatch-forensic-post.py"
readonly PYTHON_CLI

usage() {
   cat << 'USG'
Usage: dispatch-forensic-post.bash <command> [args]

Commands:
  next               Publish the next pending post in the queue
  status             Display publication status across the post vault
  publish <file>     Publish a specific post .rst file immediately

Examples:
  dispatch-forensic-post.bash status
  dispatch-forensic-post.bash next
  dispatch-forensic-post.bash publish docs/posts/post-01-haproxy-single-point-of-failure.rst
USG
   exit 1
}

main() {
   if [[ $# -eq 0 ]]; then
      usage
   fi

   if [[ ! -f "${PYTHON_CLI}" ]]; then
      echo "Error: Python dispatcher CLI not found at ${PYTHON_CLI}" >&2
      exit 1
   fi

   python3 "${PYTHON_CLI}" "$@"
}

main "$@"

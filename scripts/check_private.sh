#!/usr/bin/env bash
# Fails if the repo contains something that looks private.
# Prints locations, never the matching text, because CI logs can be public.
# Set PRIVATE_TERMS to an extended regex to check your own terms too.
set -uo pipefail
cd "$(dirname "$0")/.."
fail=0

scan() { # label, regex
  local hits
  hits=$(grep -rnIE --exclude-dir=.git --exclude=check_private.sh -e "$2" .)
  case $? in
    0) echo "FAIL: $1 in:"; echo "$hits" | cut -d: -f1,2; fail=1 ;;
    1) ;;
    *) echo "ERROR: could not scan for $1"; fail=1 ;;
  esac
}

scan "email address" '[[:alnum:]._%+-]+@[[:alnum:]-]+\.[[:alpha:]]{2,}'
scan "phone number" '(^|[^[:alnum:]])(\+?1[ .-]?)?\(?[2-9][0-9]{2}\)?[ .-]?[0-9]{3}[ .-]?[0-9]{4}([^[:alnum:]]|$)'
scan "home-folder path" '/(Users|home)/[[:alnum:]_]'
scan "iCloud path" 'Mobile Documents|com~apple~CloudDocs'

if [ -n "${PRIVATE_TERMS:-}" ]; then
  files=$(grep -rlIiE --exclude-dir=.git -e "$PRIVATE_TERMS" . 2>/dev/null)
  case $? in
    0) echo "FAIL: private term in:"; echo "$files"; fail=1 ;;
    1) ;;
    *) echo "ERROR: PRIVATE_TERMS is not a valid regex"; fail=1 ;;
  esac
fi

[ "$fail" -eq 0 ] && echo "PASS: nothing private found."
exit "$fail"

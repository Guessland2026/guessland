#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
repo=Guessland2026/guessland
trap 'echo "Einrichtung gestoppt. Keine automatische Veröffentlichung aktiviert."; read -r -p "Zum Schließen Enter drücken." || true' ERR
if ! command -v gh >/dev/null; then
  echo "GitHub CLI fehlt. Bitte zuerst installieren und die Einrichtung neu starten."
  open https://cli.github.com/
  exit 1
fi
python3 -c 'import sys; assert sys.version_info >= (3,11)'
gh auth status >/dev/null 2>&1 || gh auth login --hostname github.com --web --git-protocol https
test "$(gh api "repos/$repo" --jq '.private == false and .permissions.admin == true')" = true
config=$(osascript -e 'POSIX path of (choose file with prompt "Google OAuth Desktop-Client (JSON) wählen")')
tmp=$(mktemp -d)
python3 -m venv "$tmp/env"
"$tmp/env/bin/python" -m pip install -q google-auth-oauthlib
if gh api --paginate "repos/$repo/actions/variables" --jq '.variables[] | select(.name=="YT_MODE") | .value' > "$tmp/mode"; then
  if grep -qi '^live$' "$tmp/mode"; then echo "Live-Betrieb bereits aktiv. Abbruch."; exit 1; fi
else exit 1; fi
base="repos/$repo/environments"
if ! gh api --paginate "$base" --jq '.environments[].name' > "$tmp/envs"; then exit 1; fi
if ! grep -ixq youtube "$tmp/envs"; then
  gh api -X PUT "$base/youtube" -F 'deployment_branch_policy[protected_branches]=false' -F 'deployment_branch_policy[custom_branch_policies]=true' --silent
fi
test "$(gh api "$base/youtube" --jq .deployment_branch_policy.custom_branch_policies)" = true
policies="$base/youtube/deployment-branch-policies"
if [ "$(gh api "$policies" --jq .total_count)" = 0 ]; then
  gh api -X POST "$policies" -f name=main -f type=branch --silent
fi
test "$(gh api "$policies" --jq '.total_count==1 and .branch_policies[0].name=="main" and .branch_policies[0].type=="branch"')" = true
"$tmp/env/bin/python" connect.py "$config"
gh variable set YT_MODE --body check --repo "$repo"
echo "Drei Kanäle geprüft. Testbetrieb aktiviert. Keine Veröffentlichung."
read -r -p "Zum Schließen Enter drücken."

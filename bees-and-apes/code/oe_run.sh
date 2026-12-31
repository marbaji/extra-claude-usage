#!/bin/bash
# oe_run.sh <prompt no.> <open|covered|novideo> <repeat> <model>
W="$PWD/openended-2026-12-31"; B=$1 C=$2 K=$3 m=$4; mkdir -p "$W/out"; F="$W/out/$B-$C-$K-$m"; SB="$(cat deny.sb)"; P="$W/prompt_$B.txt"; [ $C = novideo ] && P="$W/prompt_n$B.txt"; N="$(mktemp -d)"
[ $C = novideo ] || for c in $(python3 -c "import json;print(*json.load(open('$W/batches.json'))[$B-1])"); do s=""; [ $C = covered ] && [ -d "$W/clips/${c}_covered" ] && s=_covered; cp -R "$W/clips/$c$s" "$N/$c"; done
E0=(env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=dumb OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"); TO=(perl -e 'alarm shift; exec @ARGV' ${LIMIT:-580}); D="$PWD"; cd "$N"; t0=$(date +%s)
case $m in
 astra) "${TO[@]}" "${E0[@]}" codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort='"high"' -c web_search='"disabled"' -o "$F.txt" - < "$P" > "$F.log" 2>&1; rc=$?;;
 claude-*) "${TO[@]}" "${E0[@]}" sandbox-exec -p "$SB" claude -p --safe-mode --model $m --effort high --tools Read,Bash,Write --allowedTools Read,Bash,Write --output-format stream-json --verbose < "$P" 2>"$F.err" > "$F.jsonl"; rc=$?; python3 -c "import sys,json
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except Exception: continue
    if d.get('type')=='result': print(d.get('result',''))" "$F.jsonl" > "$F.txt";;
esac
echo "$(date +%H:%M) $B $C $K $m exit $rc $(( $(date +%s)-t0 ))s answers $(grep -c '"clip"' "$F.txt" 2>/dev/null)" | tee -a "$W/out/log.txt"

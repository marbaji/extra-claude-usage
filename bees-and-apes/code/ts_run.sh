#!/bin/bash
# ts_run.sh <step 1|2> <batch> <repeat> <model>
S=$1 B=$2 K=$3 m=$4; W="$PWD/twostep-2026-12-31"; F="$W/out/${S}_$B-$K-$m"; SB="$(cat deny.sb)"; N="$(mktemp -d)"
if [ $S = 1 ]; then P="$W/prompt1_$B.txt"; J="$W/batches1.json"; C="openended-2026-12-31/clips"; else P="$W/prompt2_${B}_${K}_$m.txt"; J="$W/batches2_${K}_$m.json"; C="response-2026-12-31/clips"; fi
for c in $(python3 -c "import json;print(*json.load(open('$J'))[$B-1])"); do cp -R "$C/$c" "$N/$c"; done
E0=(env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=dumb OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"); TO=(perl -e 'alarm shift; exec @ARGV' ${LIMIT:-580}); cd "$N"; t0=$(date +%s)
case $m in
 astra) "${TO[@]}" "${E0[@]}" codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort='"high"' -c web_search='"disabled"' -o "$F.txt" - < "$P" > "$F.log" 2>&1; rc=$?;;
 *) "${TO[@]}" "${E0[@]}" sandbox-exec -p "$SB" claude -p --safe-mode --model $m --effort high --tools Read,Bash,Write --allowedTools Read,Bash,Write --output-format stream-json --verbose < "$P" 2>"$F.err" > "$F.jsonl"; rc=$?; python3 -c "import sys,json
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except Exception: continue
    if d.get('type')=='result': print(d.get('result',''))" "$F.jsonl" > "$F.txt";;
esac
echo "$(date +%H:%M) step $S batch $B run $K $m exit $rc $(( $(date +%s)-t0 ))s answers $(grep -c '"clip"' "$F.txt" 2>/dev/null)" | tee -a "$W/out/log.txt"

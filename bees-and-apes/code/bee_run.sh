#!/bin/bash
# bee_run.sh <dir> <piece> <sun> <dur> <repeat> <model> : one run; blocks; same sandbox rules as run4.sh
D=$1 P=$2 S=$3 U=$4 K=$5 m=$6; mkdir -p "$D/out"; F="$PWD/$D/out/$P-$K-$m"; [ -s "$F.txt" ] && grep -q bearing "$F.txt" && { echo exists; exit; }
PR="$(sed -e "s#@SUN@#$S#; s#@DUR@#$U#; s#@PY@#$HOME/.venvs/ape-pose/bin/python#" ${PROMPT:-prompt.txt})"; SB="$(cat ../deny.sb)"; N="$(mktemp -d)"; cp "$D/$P/bees.mp4" "$N/"
E0=(env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=dumb OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"); TO=(perl -e 'alarm shift; exec @ARGV' ${LIMIT:-580}); cd "$N"; t0=$(date +%s)
case $m in
 astra) printf '%s' "$PR" | "${TO[@]}" "${E0[@]}" codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort="\"${EFFORT:-high}\"" -c web_search='"disabled"' -o "$N/.last" - > "$F.log" 2>&1; rc=$?; cat "$N/.last" > "$F.txt" 2>/dev/null;;
 claude-*) "${TO[@]}" "${E0[@]}" sandbox-exec -p "$SB" claude -p --safe-mode --model $m --effort ${EFFORT:-high} --tools Read,Bash,Write --allowedTools Read,Bash,Write --output-format stream-json --verbose "$PR" 2>"$F.err" </dev/null > "$F.jsonl"; rc=$?; python3 -c "import sys,json
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except Exception: continue
    if d.get('type')=='result': print(d.get('result',''))" "$F.jsonl" > "$F.txt";;
 gemini-*) "${TO[@]}" "${E0[@]}" sandbox-exec -p "$SB" agy --print "$PR" --model $m --dangerously-skip-permissions --add-dir "$N" --print-timeout 570s > "$F.txt" 2>"$F.err" </dev/null; rc=$?;;
esac
echo "$(date +%H:%M) $P $K $m exit $rc $(( $(date +%s)-t0 ))s $(grep -o '{"bearing.*' "$F.txt" | tail -1 | cut -c1-330)" | tee -a "$OLDPWD/$D/out/log.txt"

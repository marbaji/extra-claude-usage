#!/bin/bash
# run.sh <testdir> <prompt no.> <open|covered> <repeat> <model...> : blocks until every model answers or 560 s pass.
# Claude and Gemini run under deny.sb with a clean environment; Codex has its own sandbox and its log is audited.
T="$1"; B="$2"; C="$3"; K="$4"; shift 4; HERE="$PWD"; O="$HERE/$T/out"; mkdir -p "$O"; SB="$(cat deny.sb)"; PR="$(cat "$T/prompt_$B.txt")"
export OMP_NUM_THREADS=1
E0=(env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=dumb OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin")
TO=(/usr/local/bin/gtimeout -k 5 ${LIMIT:-560}); [ -x "${TO[0]}" ] || TO=(perl -e 'alarm shift; exec @ARGV' ${LIMIT:-560})
for m in "$@"; do
  F="$O/$B-$C-$K-$m"; [ -s "$F.txt" ] && { echo "exists $F"; continue; }
  N="$(mktemp -d)"; [ "$C" = words ] || for c in $(grep -oE '^clip_[0-9]+|^prac_[0-9]+|moment_[a-e]' <<<"$PR" | sort -u); do s=""; [ "$C" = covered ] && [ -d "$T/${c}_covered" ] && grep -q "\"$c\"" "$T/signal.json" && s=_covered; cp -R "$T/$c$s" "$N/$c"; done
  ( cd "$N"; t0=$(date +%s)
    case "$m" in
      claude-*) "${TO[@]}" "${E0[@]}" sandbox-exec -p "$SB" claude -p --safe-mode --model "$m" --effort "${EFFORT:-max}" --tools Read,Bash,Write --allowedTools Read,Bash,Write --output-format stream-json --verbose "$PR" 2> >(cat > "$F.err") </dev/null | cat > "$F.jsonl"; rc=${PIPESTATUS[0]}
         python3 -c "import sys,json
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except Exception: continue
    if d.get('type')=='result': print(d.get('result',''))" "$F.jsonl" > "$F.txt";;
      gemini-*) "${TO[@]}" "${E0[@]}" sandbox-exec -p "$SB" agy --print "$PR" --model "$m" --dangerously-skip-permissions --add-dir "$N" --print-timeout 550s 2> >(cat > "$F.err") </dev/null | cat > "$F.txt"; rc=${PIPESTATUS[0]};;
      astra) printf '%s' "$PR" | "${TO[@]}" "${E0[@]}" codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort="\"${EFFORT:-max}\"" -c web_search='"disabled"' -o "$N/.last" - > "$F.log" 2>&1; rc=$?; cat "$N/.last" > "$F.txt" 2>/dev/null;;
    esac
    echo "$(date '+%H:%M') $B $C $K $m exit $rc $(( $(date +%s)-t0 ))s json-lines $(grep -c '"clip"' "$F.txt")" | tee -a "$O/log.txt" ) &
done; wait

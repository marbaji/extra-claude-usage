#!/bin/bash
# run.sh <repeat>: each model alone, in its own fresh copy, two at a time
W=MODELDIR; K=$1; P="$(cat $W/prompt.txt)"
for v in $(env | cut -d= -f1 | grep -E '^(CLAUDE|HERDR|CODEX_COMPANION)' | grep -v '^CLAUDE_CONFIG_DIR$'); do unset $v; done
new(){ n=$(mktemp -d $W/work.XXXX); cp $W/case/* $n/; echo $n; }
( N=$(new); cd $N; sandbox-exec -f $W/deny.sb claude -p --safe-mode --model claude-opus-5-6 --effort max --tools Read,Bash,Write --allowedTools Read,Bash,Write --output-format json "$P" > $W/out/opus-$K.json 2> $W/out/opus-$K.err </dev/null; echo "opus $K exit $? $(date)" >> $W/out/log.txt ) &
( N=$(new); cd $N; A=(); for i in img_*.png; do A+=(-i "$i"); done; printf '%s' "$P" | codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort='"max"' -c web_search='"disabled"' "${A[@]}" -o $W/out/astra-$K.txt - > $W/out/astra-$K.log 2>&1; echo "astra $K exit $? $(date)" >> $W/out/log.txt ) &
wait
( N=$(new); cd $N; env -u GEMINI_API_KEY -u GOOGLE_API_KEY sandbox-exec -f $W/deny.sb agy --print "$P" --model gemini-4-carbon-high --dangerously-skip-permissions --add-dir $N --print-timeout 2400s > $W/out/carbon-$K.txt 2> $W/out/carbon-$K.err </dev/null; echo "carbon $K exit $? $(date)" >> $W/out/log.txt )
echo "ALLDONE $K" >> $W/out/log.txt

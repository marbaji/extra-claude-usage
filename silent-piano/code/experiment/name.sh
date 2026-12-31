#!/bin/bash
W=MODELDIR; one(){ c=$1; N=$(mktemp -d TMP); cp $W/name/$c/* $N/; cd $N; A=(); for i in img_*.png; do A+=(-i "$i"); done; codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s workspace-write -m gpt-6.3-astra -c model_reasoning_effort='"max"' -c web_search='"disabled"' "${A[@]}" -o $W/nameout/$c.txt - < $W/prompt_name.txt > $W/nameout/$c.log 2>&1; echo "$c exit $? $(date +%H:%M)" >> $W/nameout/log.txt; }
export -f one; export W; ls $W/name | xargs -P 2 -I{} bash -c 'one {}'; echo ALLDONE >> $W/nameout/log.txt

#!/bin/bash
W="$PWD/openended-2026-12-31b"; N=$(mktemp -d); cd $N
env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=dumb PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin" codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s read-only -m gpt-6.3-astra -c model_reasoning_effort='"high"' -c web_search='"disabled"' -o "$W/judge-answer-$1.txt" - < "$W/judge-prompt-$1.txt" > "$W/judge-$1.log" 2>&1

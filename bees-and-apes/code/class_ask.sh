#!/bin/bash
# class_ask.sh <first|final> : Fable, not a reader, sorts sentences by act. It sees no clip, model or condition.
W="$PWD/team-2026-12-31"; N=$(mktemp -d); SB="$(cat deny.sb)"; cd $N
env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=dumb PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin" sandbox-exec -p "$SB" claude -p --safe-mode --model claude-fable-5-2 --effort high --tools "" --output-format text < "$W/class-prompt-$1.txt" > "$W/class-answer-$1.txt"

#!/bin/bash
# gem.sh CLIPID MODEL TAG : one clip, alone, in an empty folder; sound only, no printed words
N="$(cd "$(dirname "$0")/.." && pwd)"; O="$N/out/gem/$3-$1.txt"; [ -s "$O" ] && exit 0
T="$(mktemp -d)"; ffmpeg -v error -y -i "$N/clips/$1.wav" -ar 44100 -b:a 128k "$T/clip.mp3"; cd "$T"
env -u GEMINI_API_KEY -u GOOGLE_API_KEY agy --print "View the audio file clip.mp3 in the current folder with your file viewing tool, once. Write down verbatim every word spoken; write [?] where you cannot make out words. Do not run shell commands and do not make other files. Output only the words." --model "$2" --sandbox --add-dir "$T" --print-timeout 130s </dev/null > "$O.tmp" 2>&1
if grep -qE 'RESOURCE_EXHAUSTED|AGY_ERROR|quota reached' "$O.tmp" || [ ! -s "$O.tmp" ]; then echo "NOT RUN $1: $(tail -c 200 "$O.tmp")"; else mv "$O.tmp" "$O"; fi

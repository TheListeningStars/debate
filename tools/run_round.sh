#!/bin/zsh
# Wait for a round's audio download to finish, then transcribe it.
cd "${0:A:h}/.."
d=rounds/$1
until [[ -f $d/audio.m4a && -z $(ls $d 2>/dev/null | grep -E '\.(part|webm|ytdl)$') ]]; do sleep 15; done
.venv/bin/python tools/transcribe.py $d 2>&1 | grep -v Fetching | tail -2

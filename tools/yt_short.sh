#!/bin/bash
# usage: tools/yt_short.sh in.mp4 out.mp4  -> 1080x1920, original sound, 1.5 s frozen last frame with the subscribe end card (video/youtube/endcard_subscribe.png)
set -e
IN=$1; OUT=$2; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
ffmpeg -hide_banner -loglevel error -y -i "$IN" -i "$(dirname $0)/../video/youtube/endcard_subscribe.png" -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1.5[v];[v][1:v]overlay=0:0:enable='gte(t,$D)'[o];[0:a]aresample=44100,apad=pad_dur=1.5[a]" -map "[o]" -map "[a]" -t $(python3 -c "print($D+1.5)") -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -movflags +faststart "$OUT"

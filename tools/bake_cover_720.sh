#!/bin/bash
# bake_cover.sh video.mp4 cover.jpg out.mp4 : cover = first 0.1 s (silent), Instagram only. Output 720x1280 (for low-bitrate phone videos, keeps the repo small), sound level kept.
set -e
fps=$(ffprobe -v error -select_streams v:0 -show_entries stream=avg_frame_rate -of csv=p=0 "$1"); ch=$(ffprobe -v error -select_streams a:0 -show_entries stream=channels -of csv=p=0 "$1")
[ "$ch" = 1 ] && L=mono || L=stereo
ffmpeg -loglevel error -y -loop 1 -framerate 30 -t 0.1 -i "$2" -f lavfi -t 0.1 -i "anullsrc=r=44100:cl=$L" -i "$1" -filter_complex "[0:v]scale=720:1280:flags=lanczos,setsar=1,fps=30,format=yuv420p[c];[2:v]scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1,fps=30,format=yuv420p[v];[2:a]aformat=sample_rates=44100:channel_layouts=$L[a];[c][1:a][v][a]concat=n=2:v=1:a=1[ov][oa]" -map "[ov]" -map "[oa]" -c:v libx264 -preset veryfast -crf 22 -c:a aac -b:a 160k -movflags +faststart "$3"

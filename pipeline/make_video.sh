#!/bin/bash
# usage: make_video.sh <repo> <slug>  -> videos/<slug>.mp4 (~8s, 1920x1280, no audio)
R=$1; S=$2; M=$R/mockups/$S
ffmpeg -y -loglevel error \
 -i $M/$S-01-living.jpg -i $M/$S-02-bedroom.jpg -i $M/$S-06-flat.jpg \
 -filter_complex "\
[0]scale=3840:-1,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=96:s=1920x1280:fps=30,setsar=1[a];\
[1]scale=3840:-1,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=90:s=1920x1280:fps=30,setsar=1[b];\
[2]scale=3840:-1,zoompan=z='1+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih*0.45-(ih/zoom/2)':d=90:s=1920x1280:fps=30,setsar=1[c];\
[a][b]xfade=transition=fade:duration=0.6:offset=2.6[ab];[ab][c]xfade=transition=fade:duration=0.6:offset=5.0,format=yuv420p[v]" \
 -map "[v]" -c:v libx264 -preset veryfast -crf 22 -movflags +faststart -an $R/videos/$S.mp4

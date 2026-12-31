---
name: ffmpeg-video
description: Local video and audio processing with FFmpeg on Linux (inspect metadata, trim clips, extract frames, compress for sharing/TikTok, convert formats, strip audio). Use when the user asks to process, cut, analyze, compress, or convert video/audio files.
---

# FFmpeg Video & Audio (Linux server Linux)

## Safety
- Never overwrite source media files in place — write to a new output file.
- Never delete source recordings without explicit confirmation.

## Common Commands
- Inspect: `ffprobe -v error -show_entries format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 "input.mp4"`
- Lossless trim: `ffmpeg -ss 00:01:15 -to 00:02:30 -i "input.mp4" -c copy "output_trim.mp4"`
- Compress H.264: `ffmpeg -i "input.mp4" -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "output_small.mp4"`
- Extract frames: `mkdir -p frames && ffmpeg -i "input.mp4" -vf "fps=0.5,scale=1280:-1" "frames/frame_%03d.jpg"`
- Strip audio: `ffmpeg -i "input.mp4" -c:v copy -an "output_muted.mp4"`
- Audio to MP3: `ffmpeg -i "input.mp4" -vn -c:a libmp3lame -q:a 2 "output.mp3"`

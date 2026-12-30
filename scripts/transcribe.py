#!/usr/bin/env python3
"""转写视频/音频为带时间戳文本。用法: transcribe.py <文件或YouTube链接> [输出目录]
依赖: yt-dlp, ffmpeg, faster-whisper (small模型, CPU int8)"""
import os, subprocess, sys, wave
import numpy as np

def main():
    src = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(outdir, exist_ok=True)
    if src.startswith("http"):
        subprocess.run(["yt-dlp","--no-warnings","-f","bestaudio[ext=m4a]/bestaudio",
                        "-o", os.path.join(outdir,"audio.%(ext)s"), src], check=True)
        audio = os.path.join(outdir,"audio.m4a")
    else:
        audio = src
    wav = os.path.join(outdir,"audio.wav")
    subprocess.run(["ffmpeg","-y","-v","error","-i",audio,"-ar","16000","-ac","1",wav], check=True)
    w = wave.open(wav)
    data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768.0
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(data, language="zh", vad_filter=True)
    out = os.path.join(outdir,"transcript.txt")
    with open(out,"w") as f:
        for s in segs:
            f.write(f"[{s.start:07.1f}-{s.end:07.1f}] {s.text.strip()}\n")
    print(out)

if __name__ == "__main__":
    main()

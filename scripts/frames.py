#!/usr/bin/env python3
"""抽帧: 开头3秒每0.5秒一帧, 其余每3秒一帧。用法: frames.py <视频文件> [输出目录]
依赖: ffmpeg, ffprobe"""
import os, subprocess, sys

def main():
    src = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else "frames"
    os.makedirs(outdir, exist_ok=True)
    dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries",
        "format=duration","-of","csv=p=0",src]).strip())
    times = [round(0.5*i,1) for i in range(7)] + [float(t) for t in range(3,int(dur),3)]
    for t in sorted(set(times)):
        if t >= dur: continue
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(t),"-i",src,
                        "-frames:v","1",os.path.join(outdir,f"frame-{t}.png")], check=True)
    print(f"{len(times)} frames -> {outdir} (duration {dur:.1f}s)")

if __name__ == "__main__":
    main()

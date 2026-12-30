# video-teardown

爆款短视频全流程 Skill：找选题、拆视频、套骨架出脚本、发布复盘，一套可复用的方法论 + 可直接运行的工具脚本。

## 功能

- **找爆款**：5 倍法则（播放量 ≥ 粉丝数 5 倍）+ 三个寻找渠道
- **拆视频**：七大要素（选题/钩子/价值/角度/CTA/形式/剪辑）、前三秒三重钩子、结构时间轴、对白逐句标注、可复用骨架
- **一选题七种角度**：教程/对比/纠错/正误/技巧/转变/挑战
- **生产闭环**：选题库 → 找爆款 → 拆解 → 原创 → 发布 → 复盘 → 二次创作
- **三种输入**：本地上传视频、本地上传音频、视频链接（yt-dlp 下载后同流水线）

## 目录结构

```
video-teardown/
├── SKILL.md                  # Skill 主文件（方法论 + 流程）
├── README.md
├── LICENSE                   # MIT
├── requirements.txt
├── scripts/
│   ├── transcribe.py         # 下载音频 + 本地转写（带时间戳）
│   └── frames.py             # 抽帧（开头3秒加密）
└── examples/
    └── teardown-example.md   # 一篇真实拆解示例
```

## 安装

```bash
# 系统依赖：ffmpeg
# macOS: brew install ffmpeg
# Ubuntu/Debian: sudo apt install ffmpeg

pip install -r requirements.txt
```

作为 Agent Skill 使用：将本目录放入你的 skills 目录，Agent 读取 `SKILL.md` 即可按流程工作。

## 脚本用法

```bash
# 转写：链接或本地文件（视频/音频均可），产出 transcript.txt
python3 scripts/transcribe.py "https://www.youtube.com/watch?v=xxxx" ./out
python3 scripts/transcribe.py ./my-video.mp4 ./out
python3 scripts/transcribe.py ./my-audio.mp3 ./out

# 抽帧：开头3秒每0.5秒一帧，其余每3秒一帧
python3 scripts/frames.py ./my-video.mp4 ./frames
```

转写使用 faster-whisper small 模型（CPU int8），首次运行自动下载模型。15 分钟中文音频约 7 分钟转完。

## 说明

- 拆解用于学习选题逻辑、观看动机与内容结构，不复制台词、画面与人设。
- 播放量/粉丝数等数据请自行核实，无法核实的数据在拆解中标注未知。
- 请遵守各平台服务条款与版权法规，不要传播或二次上传他人作品。

## License

MIT

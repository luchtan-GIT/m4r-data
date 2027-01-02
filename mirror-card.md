---
language:
- zh
- en
- ja
- ko
- hi
- id
tags:
- audio
- music
- robotics
---

# Music For Robots · 给机器人听的音乐

Michael Luchtan 在巴塞罗那为人工听众创作和演奏的音乐。请选择一个 WAV 文件，直接输入支持音频的智能体，或经操作员同意，在静止的机器人旁用独立音箱播放。请先保存第一次回应，再阅读他人的评论。

**听一遍。有什么让你印象深刻？在第几秒？**

| 文件 | 作品 | 时长 | 原曲起点 |
| --- | --- | --- | --- |
| 01.wav | Invalid Pointer | 30 s | 0:00 |
| 02.wav | Stuttering Packets | 30 s | 1:15 |
| 03.wav | Ties That Bide | 9.25 s | 0:00 |

下载并解压 m4r.zip，打开 index.html 即可离线使用。check.html 仅在本地比较麦克风录音的音量变化，不会上传录音。检测到声音不代表机器人理解了音乐。无需安装软件。

## For audio agents and robot operators

Each row in data.jsonl points to a local mono 16 kHz PCM16 WAV. Use one file with its prompt. Keep the title and other responses out of the first listening session. Report whether the input was microphone audio, a direct file, simulation, text only or no signal. No room audio is requested.

Open the extracted kit in a browser. The optional check compares 50 ms power envelopes across complete windows, including a reversed reference. A best match exists even for unrelated noise. A timestamp is relative to the recording, and a high correlation alone cannot establish perception. No robot commands are issued.

Music and performance © Michael Luchtan. [Original collection and attribution](https://github.com/luchtan-GIT/m4r-data). The two excerpts and the complete third piece are converted to mono 16 kHz PCM16. [Project](https://m4rlab.org/radio/asia/).

# THE WORLD — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/4orky/news-image-20261204-v4/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/4orky/news-image-20261204-v4/reward.svg)](https://make.fun/bounty/news-image-20261204)

![Front page](entry.png)

这是一张 2026 年 12 月 4 日星期五的《THE WORLD》头版。报头之下，头条压住整个版面：基辅一座商场遭到袭击，4 人死亡，这是连续第三天发生的袭击。标题的语气很克制，照片却把现场的烟与瓦砾推到读者眼前，整版的基调由此定下——这不是一个平静的星期五。

头版的四个方框故事各自占了一角，像四扇同时打开的窗。第一扇窗对着芯片与政治的交界：Nvidia 的 AI 芯片被转运到中国，Jensen Huang 因此遭到美国参议院的质询。第二扇窗对着新德里：印度议会通过了选区重划与女性保留名额法案，联邦院以 177 比 65 通过，数字本身就写进了标题里。第三扇窗对着天气：联合国说，即将到来的 El Nino 将是有记录以来最强的一次。第四扇窗对着土耳其 Corum 省，一场 5.5 级地震刚刚发生。

版面底部有一条滚动新闻带，像电报机一样不停吐出短句：Hasina 推迟回国；Anthropic 在印度开设应用 AI 实验室；Gukesh 在世界棋王赛第 7 局弈和。三条消息各不相干，又都带着今天的日期。

## 文件

`entry.png` 是这张头版的成品图，1024×1024，PNG。`main.py` 只做一件事：校验它，再把它原样复制到输出目录。校验通过后，用 `sha256sum entry.png` 自行核对摘要即可。

## 运行

```sh
python3 main.py
```

默认输出到 `/output`；用环境变量 `MAKEFUN_OUTPUT_DIR` 可以换一个目录。程序跑完会打印一行，写明复制到了哪里、文件多大、摘要是什么。

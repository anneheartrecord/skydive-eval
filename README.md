[English](README_EN.md)

# Skydive 游戏实测

![License](https://img.shields.io/badge/license-MIT-blue) ![Language](https://img.shields.io/badge/language-Python_3.11%2B-3776AB)

**三局评测进行中。** 第一局在常青之塔第 100 层拿到奖杯，结算前剩 50 阳光。其余两局尚无结果。

## 为什么选这两款游戏

[黄金矿工中文版](https://www.4399.com/flash/1602_2.htm)只用一个方向键就能出钩。玩家反馈 Skydive 没过第一关。没有同期录像、精确的尝试次数和输入时间戳，这条观察只提供选题背景。

[植物大战僵尸网页版](https://game.moe.ms/)的常青之塔允许直接跳到第 100 层。种下的植物持续攻击，下一次点击可以用来加固别的路线。两款游戏对操作时机的要求不同，这个差异值得测试。结果不能用来反推模型的毫秒级时延。

## 复测方式

1. 在 Mac 版 ChatGPT 启动 [Skydive](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac)，打开网页版的迷你游戏，进入常青之塔，在跳转框输入 100。

2. 使用[同一段提示词](prompt.md)，要求原速、关闭阳光自动拾取。每局核对底部层数和初始阳光。允许重新选卡。三局在同一会话内连续尝试，策略可能沿用。

3. 录制游戏窗口。获得奖杯算赢，出现失败结算算输。末波旗帜到底时继续观察。没有结算的局单列，加载失败或进错关排除。录像只显示游戏窗口，无法单靠画面验证每次点击的来源。

4. 将每局录像命名为 `trial-1.mp4` 至 `trial-3.mp4`。[数据表](results.csv)记录录像时长和 SHA256，时长包含选卡及结算停留。原始录像留在本机。MIT 许可仅覆盖本仓库原创内容。

## 核对结果

使用 Python 3.11 或更高版本，无第三方依赖。三局齐全后运行 `python3 score.py`，或运行 `python3 score.py /path/to/videos` 同时检查录像摘要。不足三局时程序拒绝汇总。运行 `python3 -m unittest` 检查计分逻辑。

[OpenAI 的技术说明](https://openai.com/index/meet-skydive/)将默认档的 17 倍定义为相对原有电脑操作功能的视觉响应提升。这项实测只记录关卡结果，不验证该倍数。

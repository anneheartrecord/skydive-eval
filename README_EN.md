[中文](README.md)

# Skydive gameplay evaluation

![License](https://img.shields.io/badge/license-MIT-blue) ![Language](https://img.shields.io/badge/language-Python_3.11%2B-3776AB)

## Findings

**Skydive cleared two consecutive levels of Gold Miner, cleared floor 100 of Plants vs. Zombies and lost a Little War Game skirmish.** A short timing window did not prevent every successful grab. Repeating that precision or managing several urgent tasks at once looks harder in these runs.

| Game | Observed outcome | Evidence |
|---|---|---|
| 4399 Gold Miner | Two clears and two misses on level 1, one incomplete clip. Best run ended on level 3. | [Scores](goldminer/events.csv) · [Level 3](goldminer/level3.png) |
| Plants vs. Zombies | Floor 100 cleared in about 10 min 25 s of play with 50 sun left | [Trophy](tower-100.png) · [Timeline](events.csv) |
| Little War Game | Defeat at 07:28 on the game clock with 900 gold left | [Defeat](littlewargame/483.png) · [Timeline](littlewargame/events.csv) |

[Download all seven gameplay clips](https://github.com/anneheartrecord/skydive-eval/releases/tag/gameplay-20261215). Only one of three planned tower trials ran. The trophy stayed on screen for over five minutes without a restart. These observations cannot establish a reliable win rate or absolute latency.

## How Skydive works

[OpenAI describes](https://openai.com/index/meet-skydive/) a rebuilt computer use system. Earlier versions requested desktop screenshots between actions. Skydive streams the desktop continuously, even during actions, and accepts streaming voice or typed instructions. With [Mac permissions](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac), it can click, type and annotate the screen. You can redirect it mid-task.

OpenAI measured the time from seeing new information to clicking. Default and Fastest were 17× and 26× faster respectively than the same model in earlier ChatGPT computer use on Fast. That benchmark does not measure hook timing or the speed of an entire game.

## Choosing tasks and games

Try a task where the result of each step stays visible and an error can be corrected. Examples include changing chart layouts, teaching a tool by pointing to controls, or reproducing a UI bug up to the last reversible step.

Turn-based cards, untimed puzzles and pausable strategy games are promising next tests. Rhythm games, precision platformers, competitive shooters and simultaneous battles across several fronts are poor bets for consistent unattended play. These are predictions. Only the three games above were tested.

## 4399 Gold Miner

The [Chinese edition](https://www.4399.com/flash/1602_2.htm) uses a swinging hook. Five desktop recordings correct the earlier account of a first-level failure. The first two attempts ended at 550 and 611 against a target of 650. In [clip 3](https://github.com/anneheartrecord/skydive-eval/releases/download/gameplay-20261215/gold-3.mp4), the counter reached 700 against 650 and 1461 against 1195. The last visible level 3 score was 1672 against 2010, short by 338. Clip 4 reached the shop with exactly 650. Clip 5 switched away mid-level and is excluded from settled outcomes.

The original third recording shows the Skydive task overlay during play. The public [clips](goldminer/SHA256SUMS) show only the game at 10 fps, excluding unrelated desktop content. Scores are sampled before transitions. Prompts differed and the videos cannot attribute individual inputs.

## Little War Game skirmish

**Skydive lost to one Default CPU** on Ravaged as a guest on Mac on 2026-12-15. It mined gold, built a barracks, trained units and sent units out to scout. The first defeat dialog appeared at 07:28 on the game clock with 900 gold and zero population. This single browser RTS match cannot establish performance in Warcraft.

The key 71 seconds run from [05:29](littlewargame/329.png) to [06:40](littlewargame/400.png) in the recording. Population fell from 29 to 13 while gold rose from 115 to 630. Blue units were inside the base by the second frame. Replacements failed to keep pace with losses. Without input logs we cannot isolate decisions, command execution or network effects, or measure model latency.

The [defeat dialog](littlewargame/483.png) first appears at 08:03 in the video. The game clock keeps running afterward. The [event log](littlewargame/events.csv) tracks both clocks. AppleScript and System Events handled window focus and [prompt submission](littlewargame/prompt.txt). Skydive played without human takeover. Video alone cannot independently verify input provenance.

The full capture includes the lobby and stays local. The release includes the silent match clip `littlewargame-20261215.mp4` at 1280×814 and 5 fps for 08:16 or 2480 frames. The [SHA256 digest](littlewargame/SHA256SUMS) covers the match clip. The public evidence includes gameplay stills and observations. The scoring script below covers Plants vs. Zombies only.

## Plants vs. Zombies

[This browser edition](https://game.moe.ms/) lets plants keep firing while Skydive reinforces other lanes.

### Tower replication

1. Open [Skydive on Mac](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac). Select 迷你游戏 → 常青之塔 and enter 100 in the jump field.

2. Use the [same Chinese prompt](prompt.md) requesting normal speed and manual sun collection. Check the floor label and starting sun each time. Card selection is free. Strategies may carry over across attempts in the same session.

3. Record the game window. Count a trophy as a win and a defeat screen as a loss. Wait after the last flag. Track unresolved runs separately and exclude loading failures or incorrect levels. A window recording alone cannot identify who made each click.

4. Save clips as `trial-1.mp4` through `trial-3.mp4`. The [table](results.csv) gives SHA256 hashes and clip lengths including setup and outcome holds. Only the first trial is available. The MIT license covers original repository content only.

### Tower scoring

Use Python 3.11 or newer with no dependencies. Run `python3 score.py` after all three trials, or `python3 score.py /path/to/videos` to also check file hashes. Incomplete sets are rejected. Run `python3 -m unittest` for scoring tests.

### Trial 1 video audit

[Sampled observations](events.csv) use the exported clip clock. The jump field reads 100 at 00:14. The speed panel shows 1× at 00:43. Play starts at 01:00 and the trophy appears at 11:25. That gives about **10 minutes 25 seconds of play** within an 11 minute 45 second clip.

The last wave warning is visible at 06:38. At 11:24 the trophy is still absent. A short timeout at the end of the progress bar would miss this clear. The video was recorded at 5 fps and sampled at whole seconds. The auto-collect field records the requested setting, without independent verification on every run. The trophy remained on screen for over five minutes. Autonomous restart remains unverified.

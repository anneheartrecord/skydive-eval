[中文](README.md)

# Skydive gameplay evaluation

![License](https://img.shields.io/badge/license-MIT-blue) ![Language](https://img.shields.io/badge/language-Python_3.11%2B-3776AB)

**Three-trial study in progress.** The first run reached the trophy on floor 100 with 50 sun left. Two runs remain unobserved.

## Why these games

In [Gold Miner](https://www.4399.com/flash/1602_2.htm) a single key releases the swinging claw. The operator reported that Skydive failed to clear the first level. No matching recording, trial count or input timestamps are available, so this is anecdotal context only.

In [this browser edition of Plants vs. Zombies](https://game.moe.ms/), plants keep firing while the player reinforces other lanes. The tower allows a direct jump to floor 100. This contrast suggests a question about timing tolerance. Neither outcome measures latency in milliseconds.

## Replication

1. Open [Skydive on Mac](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac). Select 迷你游戏 → 常青之塔 and enter 100 in the jump field.

2. Use the [same Chinese prompt](prompt.md) requesting normal speed and manual sun collection. Check the floor label and starting sun each time. Card selection is free. Strategies may carry over across attempts in the same session.

3. Record the game window. Count a trophy as a win and a defeat screen as a loss. Wait after the last flag. Track unresolved runs separately and exclude loading failures or incorrect levels. A window recording alone cannot identify who made each click.

4. Save clips as `trial-1.mp4` through `trial-3.mp4`. The [table](results.csv) gives SHA256 hashes and clip lengths including setup and outcome holds. Recordings stay local. The MIT license covers original repository content only.

## Verification

Use Python 3.11 or newer with no dependencies. Run `python3 score.py` after all three trials, or `python3 score.py /path/to/videos` to also check file hashes. Incomplete sets are rejected. Run `python3 -m unittest` for scoring tests.

[OpenAI’s 17× figure](https://openai.com/index/meet-skydive/) compares visual response speed on the default tier with earlier computer use. This study does not test that claim.

## Trial 1 video audit

[Sampled observations](events.csv) use the exported clip clock. The jump field reads 100 at 00:14. The speed panel shows 1× at 00:43. Play starts at 01:00 and the trophy appears at 11:25. That gives about **10 minutes 25 seconds of play** within an 11 minute 45 second clip.

The last wave warning is visible at 06:38. At 11:24 the trophy is still absent. A short timeout at the end of the progress bar would miss this clear. The video was recorded at 5 fps and sampled at whole seconds. The auto-collect field records the requested setting, without independent verification on every run. The trophy remained on screen for over five minutes. Autonomous restart remains unverified.

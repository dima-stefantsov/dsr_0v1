**DSR 0v1 replay parser**

launch a 1v1 lobby without 2nd player, then see how fast can you destroy that enemy base

actual leaderboard is here in DSR Discord: https://discord.com/channels/803075049372385312/1051911277053755402/1051911333337116803

leaderboard rules:
1. only use map DS
2. only use Standard or Commanders
3. only 0v1
4. everything else should be allowed, like abusing DS bugs, microing, etc.

**How to use it?**
1. install python3 https://www.python.org/downloads/
2. install uv https://docs.astral.sh/uv/getting-started/installation/ (since you already have python3, you can just install it by running `pip install uv`)
3. put your replay(s) in `rep` folder
4. run `run.bat`, you will see an output like

```
0v1v3

file: rep/raynor_2755_ame.SC2Replay
map: Direct Strike 5.0.15.95299
mode: 1
players count: 1
players: [Player 1 - MemoriaDayoo (Terran)]
resume from replay: False
game modes: ['GameModeCommanders']
mutations: ['MutationCommanders']
race played: raynor
base destroyed loop 2755
base destroyed time 00:02:02.991071

Press any key to continue . . .
```

That's it. Good luck with 0v1 :)

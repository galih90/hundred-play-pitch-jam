[![Bounty](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) [![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/galih90/hundred-play-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) [![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/galih90/hundred-play-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# Night Market Drift — The Hundred-Play Pitch Jam

One four-line pitch for an original, highly replayable game, written for
the [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
bounty on make.fun.

> Name: Night Market Drift
> Hook: You run the only food stall in a floating night market that drifts to a new city every night, and the crowd decides what your food is worth.
> Core loop: In the first 30 seconds you pick three ingredients, light your wok, and serve your first customer before their patience lantern burns out.
> Why replay: Each night docks in one of twelve cities, each with its own regulars, banned ingredients, weather, and festivals, while your stall upgrades, secret recipes, and the regulars' gossip carry over, so no two nights ever cook the same.

Why this pitch: the replayability is concrete, not promised. Every night
the market docks somewhere new — twelve cities, each with its own
regulars, banned ingredients, weather, and festivals — while the stall
upgrades, secret recipes, and the regulars' gossip chain carry over. The
loop is small enough for a small team to build (one stall, one wok, one
customer at a time), and the first thirty seconds are a moment you can
picture immediately: three ingredients, a lit wok, a lantern burning down.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt` containing the pitch above. The program is
deterministic: every run writes the exact same bytes.

## Credits

Original entry by galih90 for the make.fun "The Hundred-Play Pitch Jam"
bounty. Licensed under the MIT License — see [LICENSE](LICENSE).

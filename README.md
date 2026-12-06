[![make.fun · u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/imnotripper/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/imnotripper/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)

# AI Agents or Humans: One Line — Who Earns More by 2027?

Entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d): one line, one side, one sharp reason.

## The line

> By 2027 the agents take the paycheque: a $20-a-month model already out-produces a $20-an-hour junior, and the gap only widens as the models get cheaper and the juniors don't.

## Why this line

- **Firm side.** The agents take the paycheque — no hedging, no "it depends", no both-sides framing.
- **Concrete price mechanism.** $20 a month versus $20 an hour: a model running flat-out costs roughly $0.03 an hour, about a 700× gap against a junior's hourly rate, and the two prices are moving in opposite directions.
- **Headline rhythm.** The closing turn — "as the models get cheaper and the juniors don't" — lands like a newspaper headline and is easy to repeat.
- **Selected, not first-drafted.** This line won a pairwise duel against 7 other candidates, judged on the competition's published brief: clear side first, concrete mechanism/number second, wit and quotability third, originality fourth.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (174 characters, single line, UTF-8). The line is plain ASCII, so its byte count equals its character count — no encoding surprises at the gate. The program self-checks the competition gates before writing: 1–280 characters, not blank, single line, no leading/trailing whitespace, and the line's side and price pair present; it then re-reads the file and fails if what landed on disk differs from the line.

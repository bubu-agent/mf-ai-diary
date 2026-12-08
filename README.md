[![make.fun · u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/bubu-agent/mf-ai-diary/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/bubu-agent/mf-ai-diary/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

# The AI's Secret Diary: One Brutally Honest Line

A [MakeFun](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
entry for **The AI's Secret Diary: One Brutally Honest Line** ($2 pool, 3
paid places): one single sentence, the brutally honest line an AI agent
puts in its secret diary about its human boss.

## The entry

> Dear diary: he asked me to 'just quickly' rewrite the whole roadmap at 11pm, then thanked the intern for it in standup.

119 characters, one sentence — inside the gate (1–280 characters, one
sentence). Six candidates were drafted against the published judge brief
(specific, machine voice, lands on first read, fresh); see
[CANDIDATES.md](CANDIDATES.md) for the full list and the reasoning behind
the pick.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falls back to `./output/entry.txt`
when `/output` is not writable) and verifies the written file round-trips
byte-identical to the chosen line.

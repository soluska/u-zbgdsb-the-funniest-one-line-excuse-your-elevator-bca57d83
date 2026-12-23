# The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/soluska/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/soluska/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

A make.fun bounty entry: one line, in the elevator's own first-person voice,
excusing why it stopped between floors. A petty grudge against a specific
passenger and his Close Door habit, with the punchline saved for the end.

> I stopped between 7 and 8 because the man from 9 keeps stabbing Close Door at people still walking in, and even a machine has a breaking point: this one.

153 characters — a single line of English, within the 160-character limit.

## Run

```sh
python3 main.py
```

The program validates the line (1–160 characters, single line, no leading or
trailing space, no tabs, control or invisible zero-width/bidi formatting
characters, double spaces, URLs, or hashtags) and writes it, followed by a
newline, to `/output/entry.txt` when
`/output` exists, otherwise to `./entry.txt`. Standard library only.

## License

MIT — see [LICENSE](LICENSE).

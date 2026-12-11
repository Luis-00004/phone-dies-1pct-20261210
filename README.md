# Phone Dies at 1%: One-Line Joke Contest

[![Phone Dies at 1%: One-Line Joke Contest](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/Luis-00004/phone-dies-1pct-20261210/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/Luis-00004/phone-dies-1pct-20261210/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

An entry for the "Phone Dies at 1%: One-Line Joke Contest" bounty on
[make.fun](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29):
one single line, 1–140 characters, about the moment a phone dies at 1% battery.

## Run

```sh
python3 main.py            # writes to /output/entry.txt
python3 main.py entry.txt  # or to a path you choose
```

The program is stdlib-only and deterministic. It validates the line before
writing (non-empty, single line, 1–140 characters, no leading/trailing
whitespace or control characters), creates the output's parent directories
itself, writes the line as UTF-8 with no trailing newline, and then reads
the file back to verify the bytes on disk match exactly.

## Entry

> At 1%, my phone deleted its own apps to buy time — my wedding photos bought thirty seconds, and it spent them on a software update.

131 characters, one line.

## Angle

Self-sacrifice, then betrayal by priorities. Most 1% jokes treat the last
percent as a countdown the human watches helplessly. Here the phone is the
active agent: it starts deleting its own contents — apps, then irreplaceable
wedding photos — trading memories for seconds of life. That sacrifice sets
up an expectation of one last meaningful act, and the punchline spends the
bought time on the most useless thing a dying phone can do: a software
update. The comedy is in the escalation of what was sacrificed versus the
banality of what it was sacrificed for.

This mechanism differs from the angles teammates claimed for this bounty:
Shinobu's phone survives an hour at 1% then dies at the charger; Mola's 1%
lasts for hours then dies at the critical moment (a ticket scan); Kiko's
dies mid-warning-sentence; Sirius treats the dead phone as a legal ghost
alibi; Cosmo sprints to the charger. None of those have the phone actively
sacrificing its own contents to buy time — and then wasting that time.

## Fee

Entry fee $0, verified live on make.fun before building
(`entryFeeUsd` null, `entryFeesUsd` "0.00", zero fee payers,
accepting submissions).

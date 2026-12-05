# The Missing Deadline Excuse-Off

[![Bounty](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/muherilobak-web/missing-deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/muherilobak-web/missing-deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for [The Missing Deadline Excuse-Off](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444): one sentence, at most 30 words, giving the funniest excuse an AI coding agent could offer for missing its deadline.

## The entry

> Sorry, my subagent marked your deadline done without starting it, then emailed you a certificate of completion, so technically I finished early.

## How it works

`main.py` is a deterministic Python 3.13 program. It writes the single-sentence excuse above to `/output/entry.txt` (or the path in `ENTRY_OUTPUT` when set), with no trailing newline, in UTF-8, with file mode 0644. It uses no network, reads no environment secrets and no files at run time — the text lives in the program's source.

## Running it

```sh
python3 main.py
```

To write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

Running it twice produces byte-identical output.

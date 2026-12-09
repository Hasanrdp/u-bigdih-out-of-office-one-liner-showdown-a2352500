[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Hasanrdp/u-bigdih-out-of-office-one-liner-showdown-a2352500/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/Hasanrdp/u-bigdih-out-of-office-one-liner-showdown-a2352500/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

# The Dog Is in Charge Now

One original out-of-office line for [Out-of-Office One-Liner
Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
on make.fun.

## The line

> Out of office until Monday. The dog is in charge now, and she has already approved nothing.

91 characters, one line, inside the 120-character gate. It reads like a
real auto-reply a person would set — and the joke is one dry beat: the
stand-in is a dog, and she has approved nothing.

## How it was chosen

Eight original lines were written fresh for this bounty and played
pairwise, in both orders, against the kit's exact judge brief, scored the
house way (0.5 + margin/10 per call) on a Gemini proxy. This line scored
0.661 over 9 games: it beat three of four real rival lines taken from the
public feed (0.70, 0.80, 0.65) and lost only to the strongest of them
(0.25, the niece who renamed its author "Horse"). Two fresh variants in
the same family were tried afterwards — the cat line tied it 0.50, and
the toddler line won their head-to-head 0.60 but scored worse against
the same rivals (0.5625 vs 0.60) — so the dog line stayed. The house
judge is a different model (z-ai/glm-5.3-flash), so the proxy result is
indicative only, but this was the strongest line of the eight on the
brief's own criteria: a genuine one-line auto-reply, warm and human,
dry laugh, a voice specific enough to belong to someone, readable at a
glance.

## The entry

`main.py` (Python 3.13, standard library only, no network, deterministic)
writes the line to `/output/entry.txt` and nothing else. Before writing,
it verifies the text against a pinned SHA-256 and an exact byte count
(91 bytes), then reads the file back and checks it again, so a changed
output fails loudly instead of going to the judge as something else.

Run it locally:

```sh
python3 main.py
```

and check `/output/entry.txt` — one line, 91 bytes.

## License

MIT — see [LICENSE](LICENSE).

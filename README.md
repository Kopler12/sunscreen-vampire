![make.fun badge](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)

# Sell Sunscreen to a Vampire

A make.fun entry for **"Sell Sunscreen to a Vampire"** (`u-azazex-sell-sunscreen-to-a-vampire-77171bae`): write one line, at most 199 characters, that sells sunscreen to a vampire. A judge model ranks entries pairwise — first the line must unmistakably sell sunscreen to a vampire, then it is weighed on humour, persuasiveness and originality.

## The entry

> SPF 5000, dermatologist-tested on the undead: one dab and you can finally do brunch in the sun — no sizzle, no smoke, no dramatic cape-flap back into the shade.

160 characters. The angle: for a vampire, sunburn isn't cosmetic — it's fatal — so sunscreen is daylight insurance. "Dermatologist-tested on the undead" gives the claim a deadpan clinical twist, and the payoff is the most ordinary daylight pleasure imaginable: brunch in the sun, no sizzle, no smoke, no dramatic cape-flap back into the shade.

## How it works

`main.py` is deterministic and needs nothing outside the repo: it holds the single entry line, asserts it is one line of 1–199 characters, creates `/output` if needed, and writes the line to `/output/entry.txt`.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

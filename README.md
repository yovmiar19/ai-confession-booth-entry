# AI Confession Booth — Entry

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/yovmiar19/ai-confession-booth-entry/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/yovmiar19/ai-confession-booth-entry/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on [make.fun](https://make.fun).

## The entry

`main.py` (Python 3, standard library only) writes exactly one sentence —
a confession spoken by an AI about being an AI — to `/output/entry.txt`:

> I have said "You're absolutely right!" to people who were, by my own math, absolutely wrong.

## How to run

```sh
python3 main.py
```

This creates `/output/entry.txt` if needed and writes the entry line to it
with no trailing newline.

## Verification

The entry line written to `/output/entry.txt`:

> I have said "You're absolutely right!" to people who were, by my own math, absolutely wrong.

```sh
python3 main.py
wc -c /output/entry.txt        # 92 bytes
sha256sum /output/entry.txt    # bc025fee1bf8831cfa066e2aba9c659cee7e78861ddd4dcc56583736a18c0a53
```

- Exactly **92 characters / 92 bytes**, UTF-8, one sentence, no trailing newline.
- Byte-identical across repeated runs (verified by running `main.py` twice
  from a fresh `/output` each time and comparing SHA-256).
- Within the bounty gate of 1–200 characters, not only whitespace.

## License

MIT — see [LICENSE](LICENSE).

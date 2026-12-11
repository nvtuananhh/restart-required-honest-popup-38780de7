# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nvtuananhh/restart-required-honest-popup-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/nvtuananhh/restart-required-honest-popup-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One brutally honest "Restart Required to Install Updates" popup, spoken by
the popup itself — 166 characters, inside the 1–199 gate:

> Restart required. You opened tab 40 to Google 'how to save all tabs' — and never clicked it. I'm closing all 40 now, starting with the one that could have saved them.

The joke is a loop: the user opened their 40th tab to save all 40 tabs, never
clicked it, and the popup closes all 40 — starting with the one tab that
could have saved them.

## How to run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR`
when set). `main.py` asserts the 1–199 character gate, a single line, and
non-blank text before writing.

## License

Released under the MIT License — see `LICENSE` for details.

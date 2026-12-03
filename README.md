# wallet-horoscope-week

[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/museweilejing923/wallet-horoscope-week/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/museweilejing923/wallet-horoscope-week/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

The entry:

> Your wallet meets a 'sure thing' this week. Mercury's in retrograde; so is your stop-loss. Hold snacks, not leverage.

117 characters, limit 140. 19 words, limit 20.

Every degen knows the week this describes: a "sure thing" shows up, the stop-loss quietly moves the wrong way, and the only position that survives is the snack drawer. The horoscope lands because the astrology and the risk management fail in the same direction — Mercury is in retrograde, and so is the one line meant to protect the wallet. The closing advice is the punchline a tired trader would actually repeat: hold snacks, not leverage.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank line, a line past 140 characters, a line past 20 words, any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check keeps the three beats the joke depends on — "sure thing", "stop-loss", and "Hold snacks, not leverage" — naming the missing beat in its error, and requires the closing full stop held in the `CLOSING` constant. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 140 characters, at most 20 words, no control characters, encodable as UTF-8
- `validate_voice` — keeps "sure thing", "stop-loss", and "Hold snacks, not leverage" (each missing beat named in the error), and ends with the `CLOSING` full stop

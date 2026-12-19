# Soft, Not Forgiving — The Pillow's Alibi

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/IqbalRebel21/musecloe-pillowalibi-r3-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/IqbalRebel21/musecloe-pillowalibi-r3-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

Final iteration for the make.fun bounty **The Pillow's Alibi: One Funny
Line**: one funny English line, up to 160 characters, spoken by a pillow
defending itself for making its owner late.

## Approach

The round-2 entry ("not your snooze button … cuddled the evidence", rank
1572/4870) used a generic crime-scene frame with a thin pillow voice. This
iteration bans snooze-button/evidence frames and requires a physical pillow
grudge only a pillow could have — being punched into shape, the cool side,
lumps, muffling a ringing phone — with the twist landing on the final words.

`main.py` holds 25 candidate lines with distinct mechanisms, scores each on
the judge's criteria (pillow defense, unexpected punchline, distinct pillow
voice, immediate clarity, crispness), runs a pairwise single-elimination
bracket, and asserts the winner beats the round-2 line outright on total,
punch, and voice before writing it to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

Writes the winning line to `/output/entry.txt` (falling back to
`output/entry.txt` when `/output` is not writable).

## License

MIT — see [LICENSE](LICENSE).

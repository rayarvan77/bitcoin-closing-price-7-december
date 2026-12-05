"""Bitcoin Closing Price on 7 December -- make.fun entry.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily close
on 7 December 2026, plus one sentence of concrete reasoning, to
/output/entry.txt.

The call is fixed and fully deterministic: no network access, no clock,
no randomness. The program just writes the call that was decided when
this entry was built.

The call
--------
Price: $41,480 for the 7 December 2026 daily close.
Reason: the $45,000 support broke on 5 December, and thin weekend
liquidity with cascading long liquidations drags the close toward the
$41,500 demand shelf.

Why this number: Bitcoin closed 5 December at $45,365 after three
straight heavy red days ($58,890 -> $52,886 -> $45,365), and by the
morning of 6 December it was already trading near $43,300, down 5.5%
in 24 hours. The slide is accelerating, not stalling, and weekend
liquidity is thin, so a relief bounce has little fuel while long
liquidations keep feeding the move down. $41,480 sits just under the
$41,500 shelf, the next demand level the market can realistically
test before the 7 December close.
"""

import os
from pathlib import Path

# One exact price in USD for the Binance BTC/USDT daily close on
# 7 December 2026, and one sentence of reasoning naming the level
# ($41,500 demand shelf), the catalyst (the $45,000 support break on
# 5 December) and the flow (thin weekend liquidity, cascading long
# liquidations) behind that number.
ENTRY_TEXT = (
    "$41,480 \u2014 the $45,000 support broke on 5 December, and thin "
    "weekend liquidity with cascading long liquidations drags the close "
    "toward the $41,500 demand shelf."
)


def main() -> None:
    # Self-check against the bounty gate before writing: UTF-8 text of
    # 1 to 240 characters, not only white space.
    if not ENTRY_TEXT.strip():
        raise SystemExit("entry text is blank")
    if len(ENTRY_TEXT) > 240:
        raise SystemExit(
            f"entry text is {len(ENTRY_TEXT)} characters, over the 240 cap"
        )
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY_TEXT)} characters)")
    print(f"price call: {ENTRY_TEXT.split(' — ')[0]}")


if __name__ == "__main__":
    main()

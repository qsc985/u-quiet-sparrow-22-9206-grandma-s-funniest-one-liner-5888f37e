# Grandma's Funniest One-Liner

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) [![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/qsc985/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard) [![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/qsc985/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

A program/v1 entry for the make.fun bounty "Grandma's Funniest One-Liner".
The program writes a single line of at most 120 characters — the funniest
text message a grandma would send — to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`). It is pure Python 3 standard library, with no
third-party dependencies, so it runs anywhere Python 3 does.

## The line

> Honey, I told my prayer group to pray for 'Gas and Snacks' because that's what your Venmo said. You're covered.

## Why it works

- **It reads like a real grandma text.** It opens with "Honey", reports a
  small domestic event in plain language, and signs off with reassurance
  instead of a punchline-shaped punchline.
- **The misunderstanding is specific and fresh.** The grandchild's Venmo
  note said the money was "for gas and snacks"; Grandma, not quite sure
  how payment-app notes work, treats "Gas and Snacks" as someone in need
  of prayer — and immediately mobilises her prayer group, the most
  powerful support network she has.
- **The last two words turn twice.** "You're covered" means the money
  covers the gas and snacks, and now the prayers cover the grandchild
  too. The joke lands in a single read, with the affection doing as much
  work as the mix-up.
- **No stock gag.** No acronym confusion, no bingo hall — just a gentle
  collision between a payment app and a prayer chain.

The program validates the line before writing it (non-blank, single
line, 1–120 characters, no stray surrounding spaces), writes it with a
trailing newline, then reads the file back to verify the round trip and
prints the character count.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/grandma-out python3 main.py
cat /tmp/grandma-out/entry.txt
```

## License

MIT

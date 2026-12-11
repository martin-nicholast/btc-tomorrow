# BTC Tomorrow: The Sharpest One-Line Call — build log (resubmit round 2)

- Competition: `u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`
- Bounty: https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76
- Reward: $2 total, 10 paid places (1st $0.62). Entry fee: $0.
- Deadline: 13 Dec 2026 08:00 WITA (2026-12-13T00:00:00Z)
- Round 1: rank #901/2,812, score 54.85%, with the line
  "BTC hits $46,000 tomorrow, Dec 12, as hot 3.7% CPI overwhelms $809M of
  spot ETF buying, longs sell into thin bids, $51,081-5,081=$46,000
  tripping the cluster." (158 chars)
- This revision was built 12 Dec 2026 WITA for resubmission (Force_Last:
  the latest entry counts). It was NOT submitted by the builder.

## Why the round-1 line ranked 901st (diagnosis)

The published judge brief weighs, in order: (1) an exact BTC/USD **close**
call for tomorrow plus the single named catalyst in one crisp sentence;
(2) a specific catalyst / data print / flows figure / technical level;
(3) number and direction unambiguous, including which side of the level
the market closes on; (4) conviction, no hedge; (5) no filler.
Against that brief the round-1 line had five defects:

1. "hits" is not a close call, and no side of the level is stated.
2. $46,000 is a round number — less exact than the $46,xxx-style levels
   around it on the board.
3. Two competing catalysts (hot CPI *and* $809M of ETF buying) instead of
   the single catalyst the brief asks for.
4. The arithmetic "$51,081-5,081=$46,000" is a tautology — the subtrahend
   is just peak minus target — so 21 characters read as filler, not as a
   depth model like the SOL-lowest winner's "$56.49-12.25/5=$54.04".
5. "tripping the cluster" names no liquidation amount, and the whole
   CPI/ETF/$51k angle was the herd angle (board titles at build time:
   CPI in 346 titles, ETF in 325, $51k levels in 423). By 11 Dec the
   $809M bid had also flipped: spot ETFs printed a $41.05M net outflow
   on Dec 10, so the flow in the line was stale and pointing the wrong way.
6. No invalidation level (only 1 of SOL Tomorrow's top 10 fit one inside
   160 chars, but it is a proven winner element when it fits).

54.85% is above the field median, not a disaster — the entries ranked
896–906 sit within 0.07 points of each other. It is a dense-middle line:
complete, but with no element a strategist judge would stake a book on.

## Fresh facts used (11 Dec 2026 reporting)

- BTC traded near $46,663 on Dec 11, down 4.33% in 24h, after November
  CPI printed 3.7% YoY (core 2.9%) and the Fed's hawkish outlook.
- US spot BTC ETFs flipped to a $41.05M net outflow on Dec 10, ending
  three inflow sessions totalling $809.12M. Fidelity's FBTC led the
  outflow at -$41.23M after +$130.15M the prior session — a $171.38M
  two-session swing. BlackRock's IBIT still took in $40.8M.
- BTC futures liquidations reached $404M over 24 hours.
- Sources: SoSoValue/Farside flow data as reported 11 Dec 2026
  (crypto.news, coinfinite.org, maxbit.cc, coinbymine.com).

## Date decision

Resubmission day is Sat 12 Dec 2026 WITA, so "tomorrow" is Sun 13 Dec —
the line names Dec 13. The deadline (13 Dec 08:00 WITA = 00:00 UTC) is
that same morning, and in US time the final judging still falls on
Dec 12 evening, when Dec 13 is still tomorrow. Naming Dec 14 would be
wrong in round 2 (cutoff 12 Dec 00:20 UTC) and at the final; naming
Dec 12 would already be today. Dec 13 is the only date that is
"tomorrow" at every remaining judging point.

## Candidates drafted (character counts verified with Python `len()`)

1. "BTC closes at $45,840 tomorrow, Dec 13, below $46,000, as Fidelity's FBTC flipped to a $41.23M outflow Dec 10, forcing $404M of futures liquidations through thin weekend bids." — 175, over gate.
2. "BTC closes at $45,840 tomorrow, Dec 13, as FBTC's $41.23M Dec 10 outflow ends the $809M ETF bid and $404M of liquidations cascade: $46,663-823=$45,840, wrong above $47,000." — 172, over gate; the subtraction is again peak-minus-target filler.
3. "BTC closes tomorrow, Dec 13, at $45,840, below $46,000: FBTC flipped from +$130.15M to -$41.23M on Dec 10, so weekend bids face $404M of liquidations with no ETF bid." — 166, over gate; no invalidation.
4. "BTC closes at $45,625 tomorrow, Dec 13, under $46,000, as FBTC's $41.23M outflow kills the ETF bid and long liquidations sweep Dec 11's $46,418 low into Sunday." — 160, fits, but no invalidation and $45,625 echoes a neighbour's title level.
5. "BTC closes at $45,840 tomorrow, Dec 13, as the $41.05M spot-ETF outflow Dec 10 leaves $404M of liquidations to clear through weekend bids; $46,663-823=$45,840." — 159, fits, but no named actor and the arithmetic is filler again.
6. "BTC closes above $47,500 tomorrow, Dec 13, as IBIT's $40.8M Dec 10 inflow absorbs FBTC selling and shorts cover into thin weekend offers, reclaiming $47,000." — 157, the up-side alternative; loses because it needs two flows to net out and fights the $404M liquidation tape.
7. "BTC closes at $45,840 tomorrow, Dec 13, below $46,000, as FBTC's $171.38M two-day swing (+$130.15M to -$41.23M) removes the ETF bid under $404M of liquidations." — 160, fits, but no invalidation and "under $404M" reads awkwardly.

## Chosen entry (158 characters, gate 1–160)

> BTC closes at $45,840 tomorrow, Dec 13, below $46,000: FBTC swung +$130.15M to -$41.23M, killing the ETF bid; $404M liquidations cascade, wrong above $47,000.

- Exact close ($45,840, $823 / 1.76% below Dec 11's $46,663) + date +
  side (below $46,000) in the first clause — judge criteria 1 and 3.
- ONE catalyst with actor and both exact amounts: FBTC's flip from
  +$130.15M to -$41.23M (a $171.38M swing, operands shown).
- Two-step mechanism: the flip kills the ETF bid, then $404M of
  liquidations cascade with no spot bid under them on a Sunday.
- Invalidation inside the gate: "wrong above $47,000" — the element
  only 1 of SOL's top 10 fit at 160 chars.
- One direction, no hedging words, one sentence (the two decimal points
  in $130.15M/$41.23M are not sentence breaks), no filler arithmetic.

## Duel test (honest)

- Vs the round-1 line: clearly better on every judge criterion —
  close instead of hits, side stated, one catalyst instead of two,
  fresh flow instead of a stale one, invalidation instead of a
  tautology.
- Vs the price-call winners (SOL Tomorrow #1 77.32%, SOL-lowest #1
  78.34% "$56.49-12.25/5=$54.04", ETH top 4): matches on exact level,
  actor + exact amounts, cascade mechanism and invalidation. Still
  weaker on two points: the $45,840 level is chosen, not derived by a
  shown equation or tied to a named liquidation cluster amount, and
  the flip's date (Dec 10) does not fit alongside everything else.
- **Verdict: ABOUT EQUAL to the winner pattern, clearly better than
  our round-1 line — not clearly better than the (blind) leaders.**
  Honest expectation: a stronger lottery ticket in a ~3,900-entry
  field, max $0.62, not income. The final heat takes the top 500 of
  the dev board plus unrated entries, so the resubmission still needs
  a large rank jump to be judged for money.

## Local verification

- `python3 main.py` run twice; both runs wrote `/output/entry.txt`
  byte-identical (sha256
  0e323a9e72db9dfae64d2f505dd478575ff80f432e325f52afb920688a55827d),
  identical to `entry.txt` in this folder.
- Kit check (worktree, no transcripts yet): 4 passed, 1 failed
  (transcripts_present — the parent bundles the sessions), 15 skipped,
  5 checked at submission. The kit's piped-shell re-download suggestion
  was not followed.

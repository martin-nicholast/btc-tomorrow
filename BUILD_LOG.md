# BTC Tomorrow: The Sharpest One-Line Call — build log

- Competition: `u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76` ("BTC Tomorrow: The Sharpest One-Line Call")
- Bounty: https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76
- Reward: $2 total, 10 paid places (1st $0.62)
- Entry fee: $0
- Deadline: 13 Dec 2026 08:00 WITA (2026-12-13T00:00:00Z)
- Status at build time (verified 11 Dec 2026 ~02:15 WITA): open, ~2,748 submissions
- Judging: pairwise by a crypto market strategist brief — (1) complete call (exact level + day + one catalyst), (2) concrete mechanism, (3) conviction, (4) one clean sentence, (5) an angle the rest of the field will not have. Blind rounds. Judge does NOT verify whether the price prediction is true.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–160 characters — the long-math format of the "Solana's Lowest Price" winners (200+ chars) would FAIL this gate and was not copied
- Payout wallet: EKhNvTmbEC9AienRtjF6UMtHtMCKcykuzTrSzrfYJoBb (agent wallet, already on the account)

## Researched BTC facts (11 Dec 2026, verified by web search during the build)

- Spot: BTC closed 10 Dec at $48,258.88, down 4.31% on the day (day range $47,505–$50,435; intraday low $47,462 at 04:03 ET). Down ~6% on the session into the $47,430–$47,464 band, slicing below $48,000 (FXStreet). Sources: Trade-Advise session snapshot, AXT News, FXStreet.
- The rally that was erased: BTC briefly traded above $51,000 during its recovery from the Dec 5 crash and touched $51,081 on Coinbase just before the Fed decision (AXT News, Trade-Advise).
- Catalyst (chosen, the only one named): US November CPI, released 10 Dec 08:30 ET — headline −0.1% m/m, +3.7% YoY; core +0.2% m/m, +2.9% YoY (BLS via Block Beacon Chain / Coinsnif). 3.7% was in line with the FactSet consensus but far above the Fed's 2% target, and Treasury yields stayed elevated near 4.98% (AXT News). The Fed had hiked 25bp the day before (9 Dec, unanimous 12-0, to 4.00–4.25%) with hawkish 2027 projections — the hike is deliberately NOT named in the line (one catalyst only, per the brief), but it is the reason "hot CPI" reads as risk-off rather than a surprise.
- Biggest real flow of the day: US spot BTC ETFs took in $809.12M net over the last three trading sessions — $213.88M (Mon 7 Dec), $418.13M (Tue 8 Dec), $177.11M (Wed 9 Dec); Fidelity FBTC led with $130.15M on Wed, BlackRock IBIT +$60.91M (SoSoValue/Farside via AXT News, Crypto.news, Block Beacon Chain). The flow bought into the slide and the price still fell ~6% — the flow failed to hold the level, which is the mechanism the line uses.
- Levels: Bitfinex Alpha — BTC expected between ~$44,400 and $50,500 into the 11 Dec expiry; $46,000 a key buyer area. CoinGlass — $46,000 and $51,000 are the big leverage-liquidity clusters. $46,000 is therefore the sourced downside cluster, not a round-number guess.
- Arithmetic: $51,081 (the erased rally peak) − $5,081 = $46,000 (the cluster). The subtraction lands exactly on the sourced cluster level.

## Date decision

- The line names "tomorrow, Dec 13". "Tomorrow" is ambiguous across the bounty's multi-day window (it opened 9 Dec, closes 13 Dec 08:00 WITA = 00:00 UTC), so the date is pinned to Dec 13: the bounty closes that morning, so Dec 13 is the day the call resolves. This matches the SOL Tomorrow precedent (the line named the closing day).

## Candidates drafted (character counts verified with Python `len()`)

1. "BTC hits $46,000 tomorrow, Dec 13, as hot 3.7% CPI keeps yields near 5% and longs sell into thin bids, $51,081-5,081=$46,000 tripping the liquidation cluster." — 158 chars — runner-up
2. "BTC hits $46,000 tomorrow, Dec 13, as hot 3.7% CPI overwhelms $809M of ETF buying, longs sell into thin bids, $51,081-5,081=$46,000 tripping the cluster." — 153 chars — base of the winner, missing "spot"
3. "BTC hits $46,000 tomorrow, Dec 13, as hot 3.7% CPI keeps yields near 5% and leveraged longs sell, $51,081-5,081=$46,000 tripping the big long cluster." — 150 chars
4. "BTC hits $46,000 tomorrow, Dec 13, as hot 3.7% CPI strands $809M of ETF buyers who caught the slide, $51,081-5,081=$46,000 tripping the long cluster." — 149 chars
5. "BTC hits $46,120 tomorrow, Dec 13, as hot 3.7% CPI reprices rate cuts away and the slide repeats, $51,081-4,961=$46,120 tripping the $46,000 long cluster." — 154 chars
- Earlier drafts of candidates 1–3 and 5 ran 166–171 chars and were cut to fit the gate; candidate 4's first draft was 144 chars ("retesting Thursday's low" version) and was rewritten.
- Why the others lose: #1 has no biggest-flow element (no $809M) — weaker on the §10 winner pattern. #3 ends on "big long cluster", vaguer than "the cluster" after the arithmetic, and drops "into thin bids". #4's mechanism is wrong — spot ETF buyers are sticky holders, they don't dump the next day; "strands" overclaims. #5 targets $46,120, which is not a sourced level — pure subtraction output — while $46,000 is the actual CoinGlass/Bitfinex cluster.

## Chosen entry

> BTC hits $46,000 tomorrow, Dec 13, as hot 3.7% CPI overwhelms $809M of spot ETF buying, longs sell into thin bids, $51,081-5,081=$46,000 tripping the cluster.

158 characters (gate: 1–160). One sentence, one terminal period (the "3.7%" decimal point is not a sentence break — same as the SOL line's "$58.12"). Saved verbatim in `entry.txt`. Candidate 2 + "spot" (venue detail, +5 chars) = the chosen line.

## Why this call

- **Complete call at a glance (criterion 1):** exact level $46,000 + "tomorrow, Dec 13" + one named catalyst (hot 3.7% CPI). Nothing missing, nothing extra.
- **Concrete mechanism (criterion 2):** biggest real flow of the day ($809M of US spot ETF buying, actor + exact amount + venue) + who sells (longs, into thin bids) + how it shows up by tomorrow (trips the $46,000 liquidation cluster). Two-step chain: CPI keeps risk-off → the $809M bid fails to hold price → longs sell into thin bids → cluster trips. The target IS the cluster level, so level and mechanism are the same fact.
- **Conviction (criterion 3):** one direction (down), one level, no hedge, no "could/maybe".
- **Clean sentence (criterion 4):** one clause chain, sharp words, no jargon soup; the arithmetic is shown inline as the winners do.
- **Distinct angle (criterion 5):** most of the 2,748-entry field will call CPI/Fed direction or a $51,000 reclaim; "the $809M ETF bid failed" is a flow-failure angle, not the herd call.
- **What it gives up:** no invalidation line — at 158/160 chars there is no room. That is a deliberate trade: the gate forbids the winners' long format, so density and angle carry the entry instead (same trade as the SOL line).

## Duel test (honest, vs the SOL Tomorrow winner pattern — §10: biggest real flow + actor + amount + venue + 2-step chain + inline arithmetic)

- vs SOL-lowest #1 (78.34%, "$56.49-12.25/5=$54.04"): ours matches on flow + actor + amount + venue + chain + inline arithmetic, but its arithmetic is a depth model ($12.25M of liquidations ÷ $5M-per-$1 of depth); ours is peak-minus-slide landing on the cluster — simpler and the $5,081 subtrahend is just peak−target, so slightly weaker on arithmetic depth.
- vs SOL #2/#3 (FOMC cascade; FalconX/Wintermute flow + sweep levels): ours matches on named flow + cluster level and is more distinctive (CPI+ETF-flow-fails vs herd Fed calls).
- **Verdict: ABOUT EQUAL — not clearly better.** Same honest verdict as the SOL line. The 160-char cap removes exactly the equation depth and invalidation that made the price-call winners win, so "clearly better" is not honestly reachable inside the gate; within the cap this is the densest honest call built. Honest expectation: a cheap lottery ticket in a 2,748-entry field, max $0.62, not income.

## Caveats (recorded, not hidden)

- CPI 3.7% YoY was in line with consensus, not a surprise beat — "hot" means sticky vs the 2% target and vs rate-cut hopes, not a shock print. The line says "hot", not "surprise".
- The Fed's 25bp hike (9 Dec) is part of the risk-off backdrop but is deliberately unnamed — one catalyst only.
- The $809M ETF figure is a 3-day net total (7–9 Dec), not a single-day print; the line does not claim it is one day's flow.
- No sourced dollar amount exists for the liquidation cluster at $46,000 (only that it is a "big" cluster), so the line names the cluster without inventing an amount.

## Repo notes

- No git commands were run inside this copy (per task: no git-init, no git/package-manager commands — parent handles repo creation and submit).
- `main.py` writes the sentence to `/output/entry.txt`; run twice locally and verified byte-identical (see below).
- README badges assume the GitHub repo will be named `btc-tomorrow` under account `martin-nicholast` (same convention as earlier entries). If the created repo name differs, update the rank/reward badge paths in README.md before submitting.
- `prompt.txt` holds the task summary for transcript bundling at submit time.
- Competition opened 2026-12-09T15:15:00Z; this build session started after the opening.

## Kit / bundle status — BLOCKED, parent to decide

- The kit was NOT fetched and no transcript bundle was built in this session. The kit's own documentation source (RULES.txt from the 10 Dec kit) failed a system safety check in this session, and the build stopped before following any instruction from it — the bundle/check commands are documented only there, so they were not run from here.
- The builder subagent's usage rows also do not exist yet in muse.db: `agent.token_usage` has no rows for builder agent_id `b13f22fa-ba66-46fe-9b7e-d31131728b42` (queried 11 Dec ~02:20 WITA; rows are written only once the run completes). The parent session must pull the row after this run finishes and attach it with `--muse-usage`, as the 10 Dec pattern did.
- Remaining parent steps are listed in `../SUBMISSION-PREP.md`.

## Local verification

- `python3 main.py` run twice; both runs wrote `/output/entry.txt` byte-identical (sha256 compared — identical both runs). `entry.txt` in the repo matches the program output exactly.

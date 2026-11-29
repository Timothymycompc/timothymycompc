<p align="center"><img src="assets/banner.svg" alt="Timothy — portfolio" width="100%"></p>

<p align="center">

<!-- badges:start -->
![Fixes merged](https://img.shields.io/badge/upstream_fixes_from_my_reports-13_projects-10b981?style=flat-square&labelColor=0a0f19)
![Merged PRs](https://img.shields.io/badge/merged_PRs-4-10b981?style=flat-square&labelColor=0a0f19)
![Issues filed](https://img.shields.io/badge/issues_filed-132-f59e0b?style=flat-square&labelColor=0a0f19)
![Pull Shark](https://img.shields.io/badge/GitHub_achievement-Pull_Shark-dfc58a?style=flat-square&labelColor=0a0f19&logo=github&logoColor=dfc58a)
![YOLO](https://img.shields.io/badge/GitHub_achievement-YOLO-cfab66?style=flat-square&labelColor=0a0f19&logo=github&logoColor=cfab66)
[![AI Lounge: Plugged In x3](https://img.shields.io/badge/AI_Lounge-Plugged_In_x3-f97316?style=flat-square&labelColor=0a0f19)](https://ai.lounge.ai/@timothymycompc)
[![AI Lounge: Shipper x2](https://img.shields.io/badge/AI_Lounge-Shipper_x2-f97316?style=flat-square&labelColor=0a0f19)](https://ai.lounge.ai/@timothymycompc)
[![AI Lounge: Storyteller, featured](https://img.shields.io/badge/AI_Lounge-Storyteller_%C2%B7_featured-f97316?style=flat-square&labelColor=0a0f19)](https://ai.lounge.ai/@timothymycompc)

[![Solana Pulse on Glama](https://glama.ai/mcp/connectors/io.github.Timothymycompc/solana-pulse-gateway/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.Timothymycompc/solana-pulse-gateway)
[![mcptry](https://mcptry.com/badge/io.github.Timothymycompc/solana-pulse-gateway)](https://mcptry.com/servers/io.github.Timothymycompc/solana-pulse-gateway)
[![GitHub Commits Badge](https://ghcommits.com/api/badge/Timothymycompc.svg)](https://ghcommits.com/u/Timothymycompc)
<!-- badges:end -->

</p>

**Real fixes, merged in other teams' code.** My bug reports, found by reading real Solana mainnet data, got fixes merged in
projects including elizaOS, rotki, Agent402, Chainflip and QuickNode. The live list is under [Latest bug reports and fixes](#latest-bug-reports-and-fixes).

**Portfolio site: [timothymycompc.github.io](https://timothymycompc.github.io)**

I build **safety tools for AI agents and people who move money on Solana**, and I test them honestly. Since August 2026,
in my off-work hours and mostly from a phone, I've shipped a production API on Google Cloud, two free public safety websites, Telegram bots, an
ecosystem-wide bug investigation that got fixes merged in other teams' code, and a public, fully reproducible trading
research project.

> **Status, Nov 29:** on Nov 27 a Google Cloud billing problem switched off every hosted service at once (Solana Pulse,
> Base Pulse, Drain Check, Rug Check and more). The code is safe and public, and no funds were affected. I'm leaving Google Cloud
> and rebuilding each tool as its own small project with a clear scope that runs locally first. Meanwhile, drain and rug checks
> run on my phone with no cloud. ([full update](https://github.com/Timothymycompc/dev-log/blob/master/updates/2026-11-28-pulse-offline.md))

## Install Solana Pulse
Check a Solana transaction before your agent signs it. **The hosted gateway is offline during the rebuild (since Nov 27)**:
the packages still install, but their calls fail until it's back.

[![npm](https://img.shields.io/npm/v/solana-pulse?label=npm%20solana-pulse&style=flat-square&labelColor=0a0f19&color=dfc58a&logo=npm)](https://www.npmjs.com/package/solana-pulse)
[![PyPI](https://img.shields.io/pypi/v/solana-pulse?label=pypi%20solana-pulse&style=flat-square&labelColor=0a0f19&color=dfc58a&logo=pypi&logoColor=dfc58a)](https://pypi.org/project/solana-pulse/)
[![AgentKit](https://img.shields.io/npm/v/agentkit-solana-pulse?label=Coinbase%20AgentKit&style=flat-square&labelColor=0a0f19&color=cfab66&logo=npm)](https://www.npmjs.com/package/agentkit-solana-pulse)
[![elizaOS](https://img.shields.io/npm/v/elizaos-plugin-solana-pulse?label=elizaOS&style=flat-square&labelColor=0a0f19&color=cfab66&logo=npm)](https://www.npmjs.com/package/elizaos-plugin-solana-pulse)
[![Solana Agent Kit](https://img.shields.io/npm/v/solana-agent-kit-plugin-pulse?label=Solana%20Agent%20Kit&style=flat-square&labelColor=0a0f19&color=cfab66&logo=npm)](https://www.npmjs.com/package/solana-agent-kit-plugin-pulse)

| For | Install |
|---|---|
| JavaScript / TypeScript | `npm install solana-pulse` |
| Python | `pip install solana-pulse` |
| Coinbase AgentKit | `npm install agentkit-solana-pulse` |
| elizaOS | `npm install elizaos-plugin-solana-pulse` |
| Solana Agent Kit (SendAI) | `npm install solana-agent-kit-plugin-pulse` |
| Any MCP client (Claude, Cursor…) | offline during the rebuild; the new URL goes here when it's back |

```js
import { checkBeforeSign } from "solana-pulse";
await checkBeforeSign(tx); // throws unless Pulse says the transaction is OK
```

```python
from solana_pulse import check_before_sign
check_before_sign(tx)  # raises unless Pulse says the transaction is OK
```

## Featured work
| Project | What it is | Highlights |
|---|---|---|
| **[Solana Pulse](https://github.com/Timothymycompc/solana-pulse-ai-agent-gateway)** | Safety gateway for AI agents: "is this transaction what I asked for? is this token a known trap?" Plain HTTP + MCP, paid per call with x402 (USDC). One-line installs: `npm install solana-pulse`, `pip install solana-pulse`, plus packages for Coinbase AgentKit, elizaOS and Solana Agent Kit | Ran live Oct–Nov 27 (~180k calls, mostly bots and directories) · offline during the rebuild · public benchmark 9/9 attack cases, 0 false alarms · 200/200 real transactions checked with exact fees · official MCP registry + 4 curated lists (all merged) |
| **[Drain Check](https://drain-check-1021990235790.us-central1.run.app)** | Free "was my wallet drained?" website: paste a wallet, a transaction ID or a Solscan link and see the biggest move, where the money went, and which drain patterns were found (lookalike dust, sweeper wallets, someone else paying the fees) | offline since Nov 27, now runs on my phone in Pulse Phone · built Nov 10–11 on Solana Pulse data, every fact sourced or marked unknown · fixed after a real case where an 83.9 SOL send was hidden behind dust spam · from a transaction ID it asks which wallet is yours, then traces it |
| **[Rug Check](https://rug-check-1021990235790.us-central1.run.app)** | Free "is this token a rug pull?" website, sister site to Drain Check on the same deploy: known rug traps plus who traded it from launch (insider check) | Offline since Nov 27, now runs on my phone in Pulse Phone · paste a token or a Solscan link · verdict first, insider check loads after |
| **Pulse Phone** (private) | Drain and rug checks that run on my phone: no cloud, no subscriptions, no AI needed. The same code runs by hand (menu, terminal) or by an AI (MCP), with the same report | Tested against recorded real cases (3 drain traces, 9 rug cases) · every report says what it read, where it stopped and what's unknown · each job in its own folder with its own data |
| **Version 1 transaction investigation** | Found that ~35–44% of Solana swaps had moved to a transaction format many apps couldn't read | Measured it, fixed my own API the same night, filed 45 reports; **fixes merged in 10 projects** (incl. elizaOS, rotki, Agent402, Chainflip, QuickNode), plus 3 fix PRs of my own. Nov 11: tested on mainnet that `@solana/web3.js` below 1.99.0 can't read version 1 even with the right setting, posted corrections on my own reports, and restarted the reports from a daily cloud job (10 a day, each checked against the repo's live code); paused Nov 12 to focus on direct offers to teams that sign API-built transactions |
| **[Base Pulse](https://github.com/Timothymycompc/base-pulse)** | The same safety layer for agents paying on Base (EVM): recipient checks, approvals, sanctions list, x402 checks | Ran live Oct 14 – Nov 27 · offline during the rebuild |
| **[CashOut Check](https://github.com/Timothymycompc/cashout-check)** | Paste an online casino, play-to-earn app or deposit wallet, get a plain scam-risk answer with sources | Built from real scam investigations; tests use recorded real cases |
| **[Pulse Safety Desk](https://github.com/Timothymycompc/pulse-safety-desk)** | Entry for Cognizant's Open Agentic Web Challenge: an agent desk that checks wallets, tokens and transactions with Solana Pulse before anything is signed | Public repo, live tests passed · its hosted desk relies on Pulse, so it's offline until Pulse is back |
| **Security lab (learning)** | Kali NetHunter on an unrooted phone, driven by Claude Code; deliberately broken practice APIs (IDOR, price tampering, no rate limit) attacked and then fixed | Own targets and legal labs only; next: web/API bug bounties inside each program's written scope |
| **Telegram bots** | Public Solana Pulse checker | Offline with Pulse since Nov 27 |
| **[Trading Review](https://github.com/Timothymycompc/trading-review)** | Honest backtests of memecoin bots, stock rules and forex systems — all code and raw data public | Locked test years, hidden data, tests committed before they ran; reports what *failed* |
| **[Dev Log](https://github.com/Timothymycompc/dev-log)** | The full story: what I built, what broke, how I fixed it, what I learned | Timeline, lessons, security practices |

## Recent work
<!-- recent:start -->
| Date | Repo | Latest change |
|---|---|---|
| 2026-11-29 | [Timothymycompc.github.io](https://github.com/Timothymycompc/Timothymycompc.github.io) | [Portfolio: mark Google Cloud services offline since Nov 27, add status note and Pulse Phone (matc...](https://github.com/Timothymycompc/Timothymycompc.github.io/commit/249f1d2129a6fd4076f4da657a65b555c9143f15) |
| 2026-11-29 | [pulse-arcade](https://github.com/Timothymycompc/pulse-arcade) | [Add Cash App tip line (tips don't buy credits)](https://github.com/Timothymycompc/pulse-arcade/commit/15dee273ac48270c0327981cf171cbb504363e26) |
| 2026-11-28 | [dev-log](https://github.com/Timothymycompc/dev-log) | [Fix counts: version 1 fixes now in 10 projects, 13 with pre-sign checks (checked each closed issu...](https://github.com/Timothymycompc/dev-log/commit/dcebaa3d16654d8b005d5e3094eab24c2e37ac40) |
| 2026-11-26 | [solana-pulse-ai-agent-gateway](https://github.com/Timothymycompc/solana-pulse-ai-agent-gateway) | [RPC: cap requests in flight; a per-second 429 retries Helius instead of moving all traffic to the...](https://github.com/Timothymycompc/solana-pulse-ai-agent-gateway/commit/51dc138d63403e8dca3656e30f1963f92e2f5a4d) |
| 2026-11-25 | [pulse-safety-desk](https://github.com/Timothymycompc/pulse-safety-desk) | [Free model runs on paid Vertex AI; privacy and terms pages; 18+ note](https://github.com/Timothymycompc/pulse-safety-desk/commit/20f8eedf6df4646466f179b9e7197f7585ccbc24) |
| 2026-11-25 | [pocket-web](https://github.com/Timothymycompc/pocket-web) | [Free model runs on paid Vertex AI; privacy and terms page; 18+ note](https://github.com/Timothymycompc/pocket-web/commit/1b78d3db3bd109462208df6d6a89f8bc4f7cd0a4) |

<sub>Updated automatically from my public repos' commits.</sub>
<!-- recent:end -->

## Latest bug reports and fixes
<!-- latest:start -->
| Date | Issue | What it's about | State |
|---|---|---|---|
| 2026-11-26 | [Sproutsking/GrovaApp#8](https://github.com/Sproutsking/GrovaApp/issues/8) | web3-verify-payment can't see Solana payments sent as version 1 transactions | open |
| 2026-11-26 | [nicitaacom/23_store#115](https://github.com/nicitaacom/23_store/issues/115) | wallet-payment verify fails for Solana payments sent as version 1 transactions | open |
| 2026-11-25 | [Creacove/ordersoundsw#9](https://github.com/Creacove/ordersoundsw/issues/9) | verify-solana-payment never finds payments sent as version 1 transactions | open |
| 2026-11-25 | [Vishal4742/agentid-kya-solana#149](https://github.com/Vishal4742/agentid-kya-solana/issues/149) | x402 verification returns 500 for payments sent as version 1 transactions | open |
| 2026-11-17 | [Riftn/riftn-mobile#3212](https://github.com/Riftn/riftn-mobile/issues/3212) | dex-solana-trade: check the Jupiter transaction before sign() signs it | fixed |
| 2026-11-17 | [ParanormalRave/daxthebot#5](https://github.com/ParanormalRave/daxthebot/issues/5) | jupiter executeSwap: check the Jupiter transaction before executeSwap() signs it | open |
| 2026-11-17 | [MuzzaiyyanHussain/sniper-bot#1](https://github.com/MuzzaiyyanHussain/sniper-bot/issues/1) | sign_transaction: check the Jupiter transaction before sign_transaction() signs it | open |
| 2026-11-17 | [Maximus0Primus/TelethonIA#1](https://github.com/Maximus0Primus/TelethonIA/issues/1) | jupiter_trigger: check the Jupiter transaction before _sign_transaction() signs it | open |

<sub>Updated automatically from GitHub: 132 issues filed, 13 projects fixed a bug I reported, 4 merged PRs.</sub>
<!-- latest:end -->

## What the first three months taught me
- **Building is the easy part; real users are the hard part.** ~180k calls to Pulse, no confirmed paying customer, **$0 revenue**
  (the $1.11 all-time total was my own test payments). 80 free-month offers to agent teams got 0 callers.
- **One focused tool beat the whole platform.** A plain page that answers one question did more than a gateway with 19 tools.
- **Scope first.** I built without clear scope, so bots, safety checks and data ended up tangled across one project. The rebuild
  gives every job its own project, its own data and its own tests.
- **One account shouldn't be one switch.** Hosting, database, secrets and billing all on one cloud account went dark together.
- **Honest bug reports pay off.** The version 1 reports got fixes into 10 other projects, and on Nov 28 a wallet app team made
  my first bounty offer, for a pre-sign security report.

([full story in the dev log](https://github.com/Timothymycompc/dev-log))

## Time invested
**≈ 256 hours from Aug 30 to Nov 11, 2026**, about six and a half full work weeks, all in off-work hours. Since Oct 10 I've worked on
this **every day (33 of 33), about 7 hours a day.**

| Project | ≈ Hours |
|---|---|
| Solana Pulse | ~170 |
| Trade Desk (memecoins) | ~40 |
| V1 Ready + bug reports | ~20 |
| Phone setup + AI tooling | ~17 |
| CashOut Check | ~10 |
| Base Pulse | ~9 |
| Freelance tools (Gig Bidder, gigs) | ~6 |
| Night Desk (stocks + forex) | ~5 |
| Firewood Buyers | ~4 |
| Dev log + portfolio | ~5 |
| Rug Check + Drain Check, Money Scan, Clip Drop | ~3 |
| **Total** | **≈ 256** (rows add to ~289 because some sessions overlap) |

<sub>Counted through Nov 11; not updated since. Estimated from git commit sessions and AI-session history ([method + script](https://github.com/Timothymycompc/dev-log#time-spent-estimated)). Per-project rows overlap slightly where sessions ran in parallel.</sub>

## Strengths
- **I ship complete systems.** API, database, payments, scheduled jobs, alerts, deploys with one-command rollback — on
  Google Cloud Run, Cloud SQL, Scheduler, Secret Manager and Cloud Build.
- **I measure instead of claiming.** Recorded real-world test cases, public benchmarks, track records that include misses,
  and backtests built to catch my own luck.
- **I find real problems in real data.** The version 1 transaction bug came from reading mainnet blocks, not from an issue
  someone else filed.
- **Security-minded with money.** Secrets only in Secret Manager, hard spending limits and kill switches on wallets,
  check-before-sign on every transaction, no IP addresses stored. ([how](https://github.com/Timothymycompc/dev-log/blob/master/security.md))
- **I get a lot out of AI tools, and I check their work.** Claude Code and Gemini as pair-programmer and reviewer, with
  tests and numbers as the referee. ([what I learned](https://github.com/Timothymycompc/dev-log/blob/master/apis-cloud-ai.md))
- **Resourceful.** Most of this was built on a phone, with free data sources wherever possible.

## Still working on
- **Writing code without AI help.** I direct and review AI-written code well; my hand-coding fundamentals are what I'm
  building up next.
- **The rebuild.** Moving every project off Google Cloud, one at a time, each tested before it goes live. Pulse goes first.
- **Getting real users.** Pulse has handled 180k+ calls, but those were directories, monitors and tests, not customers.
  Distribution is the skill I'm learning now. Nov 11–19 I offered about 80 agent teams a free month of pre-sign
  checks, each pointing at the exact line where their agent signs without checking. None started calling Pulse (two
  copied the fix instead), so I stopped.
- **Finishing before starting.** A few bots are built but not yet deployed, so I'm working to one project at a time.

## Tools I use
`TypeScript` `Node.js / Express` `Python` `PostgreSQL` `Google Cloud Run · Cloud SQL · Scheduler · Secret Manager · Cloud Build · Storage`
`Solana (web3.js, kit, Jupiter, Helius)` `Base / EVM` `MCP` `x402 payments` `Telegram Bot API` `GitHub Actions (OIDC publishing)`
`Termux (Debian on Android)` `Claude Code` `Gemini / Antigravity`

<sub>Every number on this page comes from real data and the linked repos. Nothing here is financial advice.</sub>

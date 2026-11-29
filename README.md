<p align="center"><img src="assets/banner.svg" alt="Timothy — portfolio" width="100%"></p>

<p align="center">

<!-- badges:start -->
![Fixes merged](https://img.shields.io/badge/upstream_fixes_from_my_reports-13_projects-10b981?style=flat-square&labelColor=0a0f19)
![Merged PRs](https://img.shields.io/badge/merged_PRs-4-10b981?style=flat-square&labelColor=0a0f19)
![Issues filed](https://img.shields.io/badge/issues_filed-132-f59e0b?style=flat-square&labelColor=0a0f19)
![Pull Shark x2](https://img.shields.io/badge/GitHub_achievement-Pull_Shark_x2-dfc58a?style=flat-square&labelColor=0a0f19&logo=github&logoColor=dfc58a)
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

> **Status, Nov 29:** everything that ran on my Google Cloud account is **retired**: a billing problem switched it all off at once on
> Nov 27 (Solana Pulse, Base Pulse, Drain Check, Rug Check, Pocket Web and more). The code is safe and nothing was lost. I'm rebuilding
> each tool as its own small project with a clear scope that runs locally first; the drain and rug checks already run on my phone.
> ([full update](https://github.com/Timothymycompc/dev-log/blob/master/updates/2026-11-28-pulse-offline.md))

## Install Solana Pulse
Check a Solana transaction before your agent signs it. **The hosted gateway is retired (since Nov 27)**:
the packages still install, but their calls fail until the rebuilt gateway is up.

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
| Any MCP client (Claude, Cursor…) | retired with Google Cloud; the new URL goes here when the rebuild is up |

```js
import { checkBeforeSign } from "solana-pulse";
await checkBeforeSign(tx); // throws unless Pulse says the transaction is OK
```

```python
from solana_pulse import check_before_sign
check_before_sign(tx)  # raises unless Pulse says the transaction is OK
```

## Projects
<!-- projects:start -->
| Project | What it is | Proof | Status | Links |
|---|---|---|---|---|
| **Solana Pulse** <sub>flagship</sub> | Safety gateway for AI agents: checks a transaction does exactly what was asked before signing, and whether a token is a known trap. 19 tools, MCP + HTTP, x402 USDC, packages for npm, PyPI, Coinbase AgentKit, elizaOS and Solana Agent Kit. | Benchmark 9/9 attack cases, 0 false alarms on 200 real transactions; official MCP registry + 4 curated lists. Being rebuilt off Google Cloud first. | ⚪ retired | [code](https://github.com/Timothymycompc/solana-pulse-ai-agent-gateway) |
| **Drain Check** | Free "was my wallet drained?" page: paste a wallet, transaction or Solscan link, see the biggest move, where the money went and the drain patterns found (lookalike dust, sweeper wallets, someone else paying the fees). | Fixed after a real case where an 83.9 SOL send was hidden behind dust spam. The trace now runs on my phone in Pulse Phone. | ⚪ retired | private |
| **Rug Check** | Free "is this Solana token a rug pull?" page: Pulse's token check plus who traded it from launch (insider check). | Verdict first, insider check after. The check now runs on my phone in Pulse Phone. | ⚪ retired | private |
| **Base Pulse** | The same safety layer for agents paying on Base (EVM): recipient checks, approvals, sanctions list, x402 checks. | Flagged 28/28 poisoned addresses, 0 of 88 real payments. | ⚪ retired | [code](https://github.com/Timothymycompc/base-pulse) |
| **Pulse Safety Desk** | Open Agentic Web Challenge entry (Cognizant): an agent desk that checks Solana tokens, transactions and wallets for known scam traps before anything is signed. | Public repo; live tests passed while it ran. | ⚪ retired | [code](https://github.com/Timothymycompc/pulse-safety-desk) |
| **Pocket Web** | Installable phone app and open agentic website: share anything from your phone and it picks the right agent site from the open agentic web's public list, asks your OK, and runs that site's agents in your browser. | Built for the Open Agentic Web Challenge, Nov 23-25. | ⚪ retired | [code](https://github.com/Timothymycompc/pocket-web) |
| **CashOut Check** | Paste an online casino, play-to-earn game, Telegram game bot or deposit wallet and see the known ways people lose money there, before you deposit. | Built from real scams traced by hand; tests use recorded real cases; every fact sourced. | ⚪ retired | [code](https://github.com/Timothymycompc/cashout-check) |
| **Trade Desk** | Memecoin trading desk that called Pulse's tools for its data. | Every memecoin lane lost in testing, so the lanes were retired (Nov 8-9); the results are in Trading Review. | ⚪ retired | private |
| **V1 Ready** | Measured how many Solana swaps use version 1 transactions (35-44%) and found apps that couldn't read them. | 45 reports filed; fixes merged in other teams' code (see the badges). | ⚪ retired | [fixes](https://github.com/Timothymycompc#latest-bug-reports-and-fixes) |
| **Telegram bot** | @SolanaPulseCheckBot: the public Solana Pulse checker in Telegram. | Answered from Pulse until Nov 27. | ⚪ retired | [bot](https://t.me/SolanaPulseCheckBot) |
| **Firewood Buyers** | Found likely firewood buyers in 9 North Texas towns from free public data, with a request form and an owner bot. | Free data only. | ⚪ retired | no public link |
| **Pulse Phone** <sub>private</sub> | The drain investigation and rug check, rebuilt to run on my phone: no cloud, no subscriptions, free RPC by default. A person at the terminal and an AI over MCP run the same code and get the same report. | Tested offline on recorded real cases (3 drain traces, 9 rug cases); every report says where it stopped and what's unknown. | 📱 on my phone | private |
| **Pulse Research** <sub>private</sub> | The research behind the rug and drain checks, as two local pages: how many tokens and wallets were tested, how far back, the share with each sign, and where every number came from. | Its own store; never reads the checks' data or code. | 📱 on my phone | private |
| **Ops center** <sub>private</sub> | One local page that starts when I type deb in Termux: runs every tool with any of its flags and shows each tool's reports. | Reads only each tool's manifest and asks each tool for the exact data it needs. | 📱 on my phone | private |
| **Pulse Arcade** | Keno and 21 with free play credits, in the Solana Pulse style. No real money; odds shown. | Runs on GitHub Pages. | 🟢 live | [play](https://timothymycompc.github.io/pulse-arcade/) · [code](https://github.com/Timothymycompc/pulse-arcade) |
| **Trading Review** | Honest backtests of memecoin, crypto, stock and forex systems: locked test years, hidden data, tests committed before they ran. | About 1.5k versions tested; publishes what failed, with all code and raw data. | 🔬 research | [results](https://timothymycompc.github.io/trading.html) · [code](https://github.com/Timothymycompc/trading-review) |
| **Security lab** | Kali NetHunter on an unrooted phone, driven by Claude Code; deliberately broken practice APIs (IDOR, price tampering, no rate limit) attacked and then fixed. | Own targets and legal labs only. | 🔬 research | no public link |
| **More bots** | Money Scan (open grants and bounties), Gig Bidder (job assistant, hard caps), Clip Drop (post a video everywhere). | Built, not deployed. | 🛠 built | [details](https://github.com/Timothymycompc/dev-log/blob/master/bots-and-tools.md) |
| **Dev Log** | The full story: what I built, what broke, how I fixed it, what I learned. | Timeline, lessons, security practices, every number sourced. | 🟢 live | [read](https://github.com/Timothymycompc/dev-log) |

<sub>🟢 live: open right now · 📱 on my phone: runs on my phone, no cloud · 🔬 research: research or learning · 🛠 built: built, never deployed · ⚪ retired: ran on Google Cloud; retired Nov 27 when the account was switched off</sub>
<!-- projects:end -->

## Recent work
<!-- recent:start -->
| Date | Repo | Latest change |
|---|---|---|
| 2026-11-29 | [Timothymycompc.github.io](https://github.com/Timothymycompc/Timothymycompc.github.io) | [Portfolio: projects, statuses and hours drawn from the profile's portfolio.json; Google Cloud pro...](https://github.com/Timothymycompc/Timothymycompc.github.io/commit/f356edef04024cfa97c622274b4431b86c93a5f4) |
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
<!-- hours:start -->
**≈ 317 hours from Aug 30 to Nov 29, 2026**, all in off-work hours.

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
| Dev log + portfolio | ~5 |
| Firewood Buyers | ~4 |
| Rug Check + Drain Check, Money Scan, Clip Drop | ~3 |
| **Aug 30 – Nov 11** | **≈ 256** |
| Nov 12 – Nov 29: Pulse, Pocket Web, Safety Desk, Pulse Phone, Research, Ops center, Rug/Drain Check, profile + site | **≈ 61** |
| **Total** | **≈ 317** |

<sub>Aug 30 – Nov 11 (256 h) from git commit sessions plus AI-session history; Nov 12 – Nov 29 (61 h) from commit sessions only (193 commits, active 15 of 18 days), so the recent part is a floor. Rows overlap slightly where sessions ran in parallel. [Method + script](https://github.com/Timothymycompc/dev-log#time-spent-estimated).</sub>
<!-- hours:end -->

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
